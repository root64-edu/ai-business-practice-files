"""Read the local key and open a loopback-only VWorld teaching map server."""
from pathlib import Path
import os, runpy
read_env = runpy.run_path(str(Path(__file__).with_name('fetch_public_api.py')))['read_env']
root = Path(__file__).resolve().parents[1]
key = read_env(root/'.env').get('VWORLD_API_KEY', '')
if not key:
    raise SystemExit('advanced/.env에 VWORLD_API_KEY를 설정합니다.')
os.environ['VWORLD_API_KEY'] = key
runpy.run_path(str(root/'map/serve.py'), run_name='__main__')
