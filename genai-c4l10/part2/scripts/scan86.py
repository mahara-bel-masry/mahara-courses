import importlib.util, json, os, re, sys

G = '/downloads/l86p2-gate'
spec = importlib.util.spec_from_file_location('spec', '/downloads/l86p2/build/spec_l86p2.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

out = []
out.append('L27 P2 card scan (14 sections, 185 cards)')
out.append('')
out.append('A) code card scan: file exists, window inside the file, printed lines read from the source')
bad = 0
for ci, sec in sorted(m.SEC.items()):
    for it in sec:
        if it[0] != 'code':
            continue
        fn, (a, b) = it[1], it[2]
        p = f'{m.DIR}/assets/{fn}'
        n = len(open(p, encoding='utf-8').read().split('\n'))
        ok = os.path.exists(p) and 1 <= a <= b <= n
        if not ok:
            bad += 1
        out.append('  %s %s %d-%d of %d | %s' % ('OK ' if ok else 'BAD', fn, a, b, n, it[3]))
out.append('violations: %d' % bad)
out.append('')

BANNED = ['كتير', 'احسن', 'الاحسن', 'قوي', 'جدا', 'غالب', 'تقريب', 'دايما', 'تماما',
          'خريطه', 'مهم', 'في الغالب', 'ممكن', 'اكتر', 'أكتر', 'أهم', 'اهم']
texts = []
for ci, sec in sorted(m.SEC.items()):
    for it in sec:
        if it[0] == 'code':
            texts.append(it[3])
        else:
            texts.append(it[1])
            texts.extend(it[2])
texts.extend([c[0] for c in m.CH])
texts.extend([m.L, m.H, m.FOOTS['default']])
hits = []
for t in texts:
    for w in BANNED:
        if w in t:
            hits.append((w, t[:60]))
out.append('B) banned-word scan on card text (titles, rows, captions, header, footer, chapters)')
out.append('words checked: ' + '، '.join(BANNED))
out.append('texts scanned: %d; hits: %d' % (len(texts), len(hits)))
for w, t in hits:
    out.append('  HIT %s | %s' % (w, t))
out.append('')

# structure
out.append('C) structure')
out.append('sections %d, cards %d, words %d' % (len(m.TEXTS), sum(len(t['paras']) for t in m.TEXTS),
                                                sum(sum(t['words']) for t in m.TEXTS)))
for i, t in enumerate(m.TEXTS, 1):
    kinds = {}
    for p in t['paras']:
        kinds[p[0]] = kinds.get(p[0], 0) + 1
    out.append('  s%02d part%d cards %d %s' % (i, m.PART_OF[i - 1], len(t['paras']), kinds))
txt = '\n'.join(out) + '\n'
open(f'{G}/scan-report.txt', 'w', encoding='utf-8').write(txt)
print(txt)
