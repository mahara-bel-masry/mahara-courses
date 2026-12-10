# step 9: from keeps the original cause attached
import traceback
from errors import BadRow
from pipeline import parse_row

try:
    parse_row({'id': 7, 'amount': 'N/A', 'ts': '2026-03-01T10:00:00'}, 7)
except BadRow as e:
    print('reason: %s' % e.reason, flush=True)
    print('cause type: %s' % type(e.__cause__).__name__, flush=True)
    print('cause text: %s' % e.__cause__, flush=True)
    print('')
    print('the traceback keeps both frames: the float that failed and the raise that wrapped it')
    traceback.print_exc()
print('')
print('without from, the original is still there as __context__ but the chain reads less clearly', flush=True)
