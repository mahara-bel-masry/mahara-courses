import json
from datetime import datetime
from errors import BadRow

REASONS = ['empty', 'broken json', 'missing amount', 'non numeric', 'negative', 'bad ts']

def parse_row(obj, line_no):
    if 'amount' not in obj:
        raise BadRow('missing amount', line_no, 'keys: %s' % ','.join(sorted(obj)))
    try:
        amount = float(obj['amount'])
    except (TypeError, ValueError) as e:
        raise BadRow('non numeric', line_no, repr(obj['amount'])) from e
    if amount < 0:
        raise BadRow('negative', line_no, repr(obj['amount']))
    ts = obj.get('ts', '')
    try:
        datetime.strptime(ts, '%Y-%m-%dT%H:%M:%S')
    except (TypeError, ValueError) as e:
        raise BadRow('bad ts', line_no, repr(ts)) from e
    return {'id': obj['id'], 'amount': amount}

def run(path):
    counts = dict((r, 0) for r in REASONS)
    clean = 0
    total = 0.0
    with open(path, encoding='utf-8') as f:
        for line_no, line in enumerate(f, start=1):
            if not line.strip():
                counts['empty'] += 1
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                counts['broken json'] += 1
                continue
            try:
                row = parse_row(obj, line_no)
            except BadRow as e:
                counts[e.reason] += 1
                continue
            clean += 1
            total += row['amount']
    return {'clean': clean, 'total': round(total, 2), 'counts': counts}
