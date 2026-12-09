import csv
import logging
from errors import BadRow

REASONS = ['empty city', 'qty word', 'qty negative', 'price comma', 'status case']
log = logging.getLogger('orders')


def clean_row(row, line_no):
    city = (row.get('city') or '').strip()
    if not city:
        raise BadRow('empty city', line_no)
    qty_raw = (row.get('qty') or '').strip()
    try:
        qty = int(qty_raw)
    except ValueError as e:
        raise BadRow('qty word', line_no, repr(qty_raw)) from e
    if qty < 0:
        raise BadRow('qty negative', line_no, repr(qty_raw))
    price_raw = (row.get('price') or '').strip()
    if ',' in price_raw:
        raise BadRow('price comma', line_no, repr(price_raw))
    price = float(price_raw)
    status = (row.get('status') or '').strip()
    if status != status.lower():
        raise BadRow('status case', line_no, repr(status))
    return {'order_id': row['order_id'], 'city': city, 'qty': qty, 'price': price, 'status': status}


def run(path):
    counts = dict((r, 0) for r in REASONS)
    clean, total = 0, 0.0
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ['order_id', 'city', 'qty', 'price', 'status']:
            raise BadRow('header', 1, ','.join(reader.fieldnames or []))
        for line_no, row in enumerate(reader, start=2):
            try:
                r = clean_row(row, line_no)
            except BadRow as e:
                counts[e.reason] += 1
                log.warning('rejected %s at line %d', e.reason, e.line_no)
                continue
            clean += 1
            total += r['qty'] * r['price']
    return {'clean': clean, 'total': round(total, 2), 'counts': counts}
