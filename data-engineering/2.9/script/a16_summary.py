# step 17: read the report back and print the numbers the description cites
import json
with open('data/report.json', encoding='utf-8') as f:
    report = json.load(f)
bad = sum(report['counts'].values())
lines = report['clean'] + bad
print('lines: %d' % lines)
print('clean: %d' % report['clean'])
print('bad: %d' % bad)
print('clean share: %.1f percent' % (100.0 * report['clean'] / lines))
print('reasons: %d' % len(report['counts']))
print('total amount: %.2f EGP' % report['total'])
print('')
print('the report is the only place these numbers come from; nothing here recounts the file')
