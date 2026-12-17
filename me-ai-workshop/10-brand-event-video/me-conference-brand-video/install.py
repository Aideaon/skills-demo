"""Install this self-contained skill and prepare its local browser renderer."""
import argparse
from datetime import datetime
import filecmp
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def same_tree(left, right):
    def files(root):
        return {p.relative_to(root) for p in root.rglob("*") if p.is_file()}
    found = files(left)
    return found == files(right) and all(filecmp.cmp(left / f, right / f, shallow=False) for f in found)


def main():
    src = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--destination", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "skills")
    args = parser.parse_args()
    name = re.search(r"^name: ([a-z0-9-]+)$", (src / "SKILL.md").read_text(), re.M)[1]
    for executable in ("node", "ffmpeg", "ffprobe"):
        if not shutil.which(executable):
            parser.error(f"缺少 {executable}，请先把它加入 PATH")
    subprocess.run(["node", str(src / "engine/run.cjs"), "doctor", "--setup"], check=True)
    root = args.destination.expanduser().resolve()
    dest = root / name
    if dest.resolve() == src or (dest.exists() and same_tree(src, dest)):
        print(f"已安装且一致：{dest}")
        return
    if dest.exists():
        existing = re.search(r"^name: ([a-z0-9-]+)$", (dest / "SKILL.md").read_text(), re.M)
        if not existing or existing[1] != name or dest.is_symlink():
            parser.error("目标是其他文件或链接，安装中止")
    root.mkdir(parents=True, exist_ok=True)
    backup = None
    with tempfile.TemporaryDirectory(prefix=".skill-install-", dir=root) as temporary:
        staged = Path(temporary) / name
        shutil.copytree(src, staged)
        if dest.exists():
            backup_root = root / ".backups"
            backup_root.mkdir(exist_ok=True)
            backup = backup_root / f"{name}-{datetime.now():%Y%m%d-%H%M%S-%f}"
            dest.rename(backup)
        try:
            staged.rename(dest)
        except OSError:
            if backup:
                backup.rename(dest)
            raise
    print(f"安装完成：{dest}")
    if backup:
        print(f"此前版本：{backup}")


if __name__ == "__main__":
    main()
