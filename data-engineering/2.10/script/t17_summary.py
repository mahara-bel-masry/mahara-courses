# step 17: read the numbers back from the files, not from the screen
import json, os
rep_lines = open('data/run.log', encoding='utf-8').read().strip().split('\n')
warn = [l for l in rep_lines if l.startswith('WARNING')]
exp = json.load(open('data/expected.json', encoding='utf-8'))
print('log lines: %d' % len(rep_lines))
print('warning lines: %d' % len(warn))
print('expected bad: %d' % exp['bad'])
print('log matches the seed: %s' % (len(warn) == exp['bad']))
print('log bytes: %d' % os.path.getsize('data/run.log'))
print('')
print('the log is a file you can grep, and the seed is a file you can compare against')
