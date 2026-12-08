"""Step 1: the data is regenerated from its seed and must match the shipped file."""
import hashlib, os, shutil, subprocess, sys, tempfile
from common import versions

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def main():
    versions()
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    shipped = os.path.join(here, "data", "orders.csv")
    tmp = tempfile.mkdtemp()
    shutil.copy(os.path.join(here, "data", "make_data.py"), tmp)
    os.mkdir(os.path.join(tmp, "data"))
    out = subprocess.run([sys.executable, "make_data.py"], cwd=tmp, capture_output=True, text=True)
    print(out.stdout.strip())
    print("exit", out.returncode)
    rebuilt = os.path.join(tmp, "data", "orders.csv")
    print("shipped sha256", sha(shipped)[:16])
    print("rebuilt sha256", sha(rebuilt)[:16])
    print("identical", sha(shipped) == sha(rebuilt))
    shutil.rmtree(tmp)

main()
