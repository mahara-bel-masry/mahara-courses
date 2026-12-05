import importlib.util

s = importlib.util.spec_from_file_location('m', '/downloads/l28p1/build/spec_28p1.py')
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)

out = ['L28 P1 card scan (14 sections, 132 cards)', '',
       'A) code card scan: file exists, window inside the file']
bad = 0
for ci, t in enumerate(m.TEXTS, 1):
    for sp in t['paras']:
        if sp[0] != 'code':
            continue
        fn, (a, b) = sp[1], sp[2]
        n = len(open(f"/downloads/l28p1/build/assets/{fn}", encoding='utf-8').read().split('\n'))
        ok = 1 <= a <= b <= n
        bad += 0 if ok else 1
        out.append('  %s %s %d-%d of %d | %s' % ('OK ' if ok else 'BAD', fn, a, b, n, sp[5]))
out.append('violations: %d' % bad)
out.append('')

BAN = ['كتير', 'احسن', 'الاحسن', 'قوي', 'جدا', 'غالب', 'تقريب', 'دايما', 'تماما',
       'خريطه', 'مهم', 'في الغالب', 'ممكن', 'اكتر', 'أكتر', 'أهم', 'اهم']
texts = []
for t in m.TEXTS:
    for sp in t['paras']:
        if sp[0] == 'code':
            texts.append(sp[5])
        else:
            texts.append(sp[1])
            texts.extend(sp[2])
texts.extend([c[0] for c in m.CH])
texts.extend([m.L, m.H, m.FOOTS['default']])
hits = [(w, x[:60]) for x in texts for w in BAN if w in x]
out.append('B) banned-word scan on card text (titles, rows, captions, header, footer, chapter titles)')
out.append('words checked: ' + '، '.join(BAN))
out.append('texts scanned: %d; hits: %d' % (len(texts), len(hits)))
for w, x in hits:
    out.append('  HIT %s | %s' % (w, x))
out.append('')
out.append('C) structure')
out.append('sections %d, cards %d, words %d' % (len(m.TEXTS), sum(len(t['paras']) for t in m.TEXTS),
                                                sum(sum(t['words']) for t in m.TEXTS)))
for i, t in enumerate(m.TEXTS, 1):
    k = {}
    for p in t['paras']:
        k[p[0]] = k.get(p[0], 0) + 1
    out.append('  s%02d part%d cards %d %s' % (i, m.PART_OF[i - 1], len(t['paras']), k))
open('/downloads/l28p1-gate/scan-report.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out[:8]))
print(out[-2])
print(out[-1])
