import sys, os
from common import version_line
print(version_line())
inside = sys.prefix != sys.base_prefix
print("python version  :", sys.version.split()[0])
print("inside a venv   :", inside)
print("venv folder name:", os.path.basename(sys.prefix) if inside else "(none)")
