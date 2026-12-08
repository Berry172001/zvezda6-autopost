# Снять старые отложенные (unsched.py) и сразу поставить план заново (schedule.py).
import subprocess, sys, os
h = os.path.dirname(os.path.abspath(__file__))
for s in ("unsched.py", "schedule.py"):
    r = subprocess.run([sys.executable, os.path.join(h, s)])
    if r.returncode: sys.exit(r.returncode)
