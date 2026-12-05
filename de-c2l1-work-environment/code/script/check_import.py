import sys
from common import version_line
print(version_line())
import humanize
print("humanize version:", humanize.__version__)
print("loaded from inside this environment:", humanize.__file__.startswith(sys.prefix))
print("1605000 ->", humanize.intcomma(1605000))
