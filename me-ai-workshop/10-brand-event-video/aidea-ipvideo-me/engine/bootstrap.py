#!/usr/bin/env python3
"""Install isolated runtime dependencies; no API calls, no sudo, no global changes."""
import os,sys,json,platform,shutil,subprocess,urllib.request,hashlib,tarfile,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def get(url):
 with urllib.request.urlopen(url,timeout=120) as r:return r.read()
def setup():
 os.chdir(ROOT);env=os.environ.copy();node=shutil.which('node')
 if node:
  try:
   version=tuple(map(int,subprocess.check_output([node,'-p','process.versions.node']).decode().strip().split('.')));node=node if version>=(22,13,0) else None
  except Exception:node=None
 if not node:
  # Official Node LTS distribution, checksum-verified, installed under this project.
  records=json.loads(get('https://nodejs.org/dist/index.json'));v=next(x['version'] for x in records if x['lts'] and int(x['version'][1:].split('.')[0])>=22)
  arch={'arm64':'arm64','aarch64':'arm64','x86_64':'x64','AMD64':'x64'}.get(platform.machine());system={'Darwin':'darwin','Linux':'linux','Windows':'win'}.get(platform.system())
  if not arch or not system:raise RuntimeError('Unsupported OS/architecture for automatic Node install')
  name=f'node-{v}-{system}-{arch}';ext='zip' if system=='win' else 'tar.gz';filename=f'{name}.{ext}';base=f'https://nodejs.org/dist/{v}/';data=get(base+filename);checks=get(base+'SHASUMS256.txt').decode();expected=next(line.split()[0] for line in checks.splitlines() if line.split()[-1]==filename);assert hashlib.sha256(data).hexdigest()==expected,'Node checksum mismatch'
  dest=ROOT/'.runtime';dest.mkdir(exist_ok=True);archive=dest/filename;archive.write_bytes(data)
  if ext=='zip':
   with zipfile.ZipFile(archive) as z:
    assert all(not p.startswith(('/','\\')) and '..' not in Path(p).parts for p in z.namelist());z.extractall(dest)
  else:
   with tarfile.open(archive) as t:
    for m in t.getmembers():
     target=(dest/m.name).resolve();assert target.is_relative_to(dest.resolve()),'Unsafe archive path'
     if m.issym() or m.islnk():assert (target.parent/m.linkname).resolve().is_relative_to(dest.resolve()),'Unsafe archive link'
    if sys.version_info>=(3,12):t.extractall(dest,filter='data')
    else:t.extractall(dest)
  archive.unlink();bindir=dest/name/('' if system=='win' else 'bin');node=str(bindir/('node.exe' if system=='win' else 'node'));env['PATH']=str(bindir)+os.pathsep+env['PATH']
 else:env['PATH']=str(Path(node).parent)+os.pathsep+env['PATH']
 (ROOT/'.runtime').mkdir(exist_ok=True);(ROOT/'.runtime/node-path.json').write_text(json.dumps({'node':node}))
 venv=ROOT/'.venv';py=venv/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
 if not py.exists():subprocess.run([sys.executable,'-m','venv',str(venv)],check=True)
 subprocess.run([str(py),'-m','pip','install','-r','requirements.txt'],check=True,env=env)
 npm=shutil.which('npm.cmd' if os.name=='nt' else 'npm',path=env['PATH']);assert npm,'npm unavailable'
 subprocess.run([npm,'ci','--no-audit','--no-fund'],check=True,env=env,shell=os.name=='nt')
 subprocess.run([node,'scripts/runtime.mjs','doctor'],check=True,env=env)
 print('准备完成。运行：python3 run.py demo；或 python3 run.py render /path/to/project.json')
if __name__=='__main__':setup()
