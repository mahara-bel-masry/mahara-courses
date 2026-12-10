# builds data/events.jsonl with a known number of injected faults, plus data/truncated.json
import json, random, os
random.seed(29)
N = 50000
BAD_NONNUM, BAD_MISSING, BAD_NEG, BAD_TS, BAD_JSON, BAD_EMPTY = 700, 500, 400, 300, 200, 100
rows = []
for i in range(1, N + 1):
    rows.append(json.dumps({'id': i, 'amount': '%.2f' % random.uniform(10, 900), 'currency': 'EGP',
                            'ts': '2026-03-%02dT10:%02d:00' % (random.randint(1, 28), random.randint(0, 59))},
                           ensure_ascii=False))
idx = random.sample(range(N), BAD_NONNUM + BAD_MISSING + BAD_NEG + BAD_TS + BAD_JSON + BAD_EMPTY)
p = 0
for k in range(BAD_NONNUM):
    i = idx[p]; p += 1
    rows[i] = rows[i].replace('"amount": "', '"amount": "N/A ')
for k in range(BAD_MISSING):
    i = idx[p]; p += 1
    d = json.loads(rows[i]); d.pop('amount'); rows[i] = json.dumps(d, ensure_ascii=False)
for k in range(BAD_NEG):
    i = idx[p]; p += 1
    d = json.loads(rows[i]); d['amount'] = '-%s' % d['amount']; rows[i] = json.dumps(d, ensure_ascii=False)
for k in range(BAD_TS):
    i = idx[p]; p += 1
    d = json.loads(rows[i]); d['ts'] = '2026-13-45 99:99'; rows[i] = json.dumps(d, ensure_ascii=False)
for k in range(BAD_JSON):
    i = idx[p]; p += 1
    rows[i] = rows[i][:len(rows[i]) // 2]
for k in range(BAD_EMPTY):
    i = idx[p]; p += 1
    rows[i] = ''
with open('data/events.jsonl', 'w', encoding='utf-8') as f:
    f.write('\n'.join(rows) + '\n')
with open('data/truncated.json', 'w', encoding='utf-8') as f:
    f.write('{"currency": "EGP", "rate": 48.5')
print('lines written: %d' % N)
print('injected: non numeric %d | missing amount %d | negative %d | bad ts %d | broken json %d | empty %d'
      % (BAD_NONNUM, BAD_MISSING, BAD_NEG, BAD_TS, BAD_JSON, BAD_EMPTY))
print('total bad: %d' % (BAD_NONNUM + BAD_MISSING + BAD_NEG + BAD_TS + BAD_JSON + BAD_EMPTY))
print('expected clean: %d' % (N - (BAD_NONNUM + BAD_MISSING + BAD_NEG + BAD_TS + BAD_JSON + BAD_EMPTY)))
print('events.jsonl bytes: %d' % os.path.getsize('data/events.jsonl'))
