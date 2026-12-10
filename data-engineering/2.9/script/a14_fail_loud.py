# step 15: one file that is not row data at all has to fail loudly
import json, sys
from errors import BadRow

def load_config(path):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise BadRow('broken json', 1, '%s: %s' % (path, e)) from e

for path in ['data/truncated.json']:
    try:
        print('%s -> %r' % (path, load_config(path)))
    except BadRow as e:
        print('%s -> BadRow: %s' % (path, e))
        print('cause: %s' % type(e.__cause__).__name__)
        print('exit code 1: a config that cannot be read must stop the run, not be counted and skipped')
        sys.exit(1)
