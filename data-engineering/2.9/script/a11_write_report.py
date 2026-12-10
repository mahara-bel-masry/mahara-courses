# step 12: the report is a file, so the next step does not recompute it
import json
from pipeline import run
report = run('data/events.jsonl')
with open('data/report.json', 'w', encoding='utf-8') as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('written: data/report.json')
print('clean: %d' % report['clean'])
print('bad: %d' % sum(report['counts'].values()))
