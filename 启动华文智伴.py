"""用 Python 3.12 运行。环境始终相对于项目根目录。"""
import os
from pathlib import Path
import subprocess
import sys
import venv

ROOT = Path(__file__).resolve().parent
if __name__ == '__main__':
    if sys.version_info[:2] != (3, 12):
        sys.exit('请安装 Python 3.12，再用该版本启动。')
    os.chdir(ROOT)
    os.environ['PYTHONUTF8'] = '1'
    env = ROOT / '.venv'
    python = env / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')
    if not python.is_file():
        print('首次启动，正在创建项目环境…', flush=True)
        venv.create(env, with_pip=True)
    deps = ROOT / 'week15_部署/requirements.txt'
    mark = env / 'installed-huawen.txt'
    if not mark.exists() or mark.read_bytes() != deps.read_bytes():
        print('首次安装或依赖更新，需要联网。', flush=True)
        subprocess.run([python, '-m', 'pip', 'install', '-r', deps], check=True)
        mark.write_bytes(deps.read_bytes())
    sys.exit(subprocess.call([python, '-m', 'streamlit', 'run', 'week15_部署/app.py',
                              '--server.address', '127.0.0.1', '--browser.serverAddress', '127.0.0.1',
                              '--browser.gatherUsageStats', 'false']))
