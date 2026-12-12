import os; os.environ["ONLY"]="2026-12-12T18:45:00+03:00"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"schedule.py"),encoding="utf-8").read())
