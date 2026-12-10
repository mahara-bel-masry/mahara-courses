# step 5: else runs when nothing failed, finally runs always
def run(v):
    log = []
    try:
        n = float(v)
        log.append('try ok')
    except ValueError:
        log.append('except')
    else:
        log.append('else')
    finally:
        log.append('finally')
    return log

for v in ['12.5', 'N/A']:
    print('%-5s -> %s' % (v, ' | '.join(run(v))))
print('')
print('finally is where the file gets closed, even when the row is bad')
