import sys,os,json,subprocess,shutil
from pathlib import Path
r=Path(__file__).resolve().parent
node=shutil.which('node');f=r/'.runtime/node-path.json'
if f.exists():node=json.loads(f.read_text())['node']
if not node:raise SystemExit('请先运行 python3 bootstrap.py')
os.chdir(r);env=os.environ.copy();env['PATH']=str(Path(node).parent)+os.pathsep+env['PATH'];raise SystemExit(subprocess.call([node,'scripts/runtime.mjs',*sys.argv[1:]],env=env))
