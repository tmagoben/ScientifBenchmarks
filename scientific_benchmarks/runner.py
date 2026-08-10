import json
from .tasks import TASKS
def run_all(): return [f() for f in TASKS]
def main(): print(json.dumps({'benchmarks':run_all()},indent=2))
if __name__=='__main__': main()
