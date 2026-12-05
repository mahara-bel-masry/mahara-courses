#!/usr/bin/env python3
"""Fast first-pass split of an L27 part into paragraph clips (no ASR).

Word-share prior snapped to real pauses by a monotonic DP, then a local
refinement that moves each boundary to the nearby pause that best equalises the
words-per-second of the two paragraphs around it. Prints every paragraph rate so
outliers are visible; split27.py (ASR) is the fix for parts with outliers.

usage: python3 split_cheap27.py PART [PART...]
"""
import glob, json, os, re, subprocess, sys, statistics, importlib.util

AUD = '/downloads/l27p2/audio'
VOICE = '/downloads/l27p2/build/voice/l27'


def dur(p):
    return float(subprocess.check_output(
        ['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).strip())


def silences(p, noise='-35dB', d='0.28'):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af',
                        'silencedetect=noise=%s:d=%s' % (noise, d), '-f', 'null', '-'],
                       capture_output=True, text=True, errors='ignore')
    st = [float(x) for x in re.findall(r'silence_start:\s*([0-9.]+)', r.stderr)]
    en = [float(x) for x in re.findall(r'silence_end:\s*([0-9.]+)', r.stderr)]
    return list(zip(st, en))


def align(prior, cands):
    n, m = len(prior), len(cands)
    INF = float('inf')
    best = [[INF] * m for _ in range(n)]
    back = [[-1] * m for _ in range(n)]
    for i in range(m):
        best[0][i] = abs(cands[i][1] - prior[0])
    for k in range(1, n):
        for i in range(m):
            bi, bv = -1, INF
            for j in range(i):
                if best[k - 1][j] < bv:
                    bv, bi = best[k - 1][j], j
            if bi >= 0:
                best[k][i] = bv + abs(cands[i][1] - prior[k])
                back[k][i] = bi
    i = min(range(m), key=lambda x: best[n - 1][x])
    out = [i]
    for k in range(n - 1, 0, -1):
        i = back[k][i]
        out.append(i)
    return [cands[x] for x in reversed(out)]


def refine(bounds, words, cands, med, window=6.0, passes=2):
    b = list(bounds)
    for _ in range(passes):
        for k in range(1, len(b) - 1):
            lo, hi = b[k - 1] + 0.8, b[k + 1] - 0.8
            bt, bs = b[k], None
            for a, e in cands:
                if abs(e - b[k]) > window or not (lo < e < hi):
                    continue
                rl = words[k - 1] / max(e - b[k - 1], 0.01)
                rr = words[k] / max(b[k + 1] - e, 0.01)
                s = abs(rl - med) + abs(rr - med)
                if bs is None or s < bs - 1e-9:
                    bs, bt = s, e
            b[k] = bt
    return b


def main():
    spec = importlib.util.spec_from_file_location('spec', '/downloads/l27p2/build/spec_27p2.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    os.makedirs(VOICE, exist_ok=True)
    for pn in [int(x) for x in sys.argv[1:]]:
        wav = f'{AUD}/part{pn:02d}.wav'
        if not os.path.exists(wav):
            a, b = f'{AUD}/p{pn:02d}a.wav', f'{AUD}/p{pn:02d}b.wav'
            ins = ['-i', a] + (['-i', b] if os.path.exists(b) else [])
            n = len(ins) // 2
            fc = ''.join('[%d:a]' % i for i in range(n)) + f'concat=n={n}:v=0:a=1'
            subprocess.run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc,
                            '-ar', '24000', '-ac', '1', wav], check=True)
        D = dur(wav)
        paras = []
        for ci, t in enumerate(m.TEXTS, 1):
            if m.PART_OF[ci - 1] != pn:
                continue
            for k, line in enumerate(t['lines']):
                paras.append((ci, k + 1, len(line.split()), line))
        words = [p[2] for p in paras]
        cands = [s for s in silences(wav) if 0.3 < s[1] < D - 0.2]
        cum, prior = 0, []
        for w in words[:-1]:
            cum += w
            prior.append(D * cum / sum(words))
        pick = align(prior, cands)
        bounds = [0.0] + [p[1] for p in pick] + [D]
        r0 = [words[k] / max(bounds[k + 1] - bounds[k], 0.01) for k in range(len(words))]
        med = statistics.median(r0)
        bounds = refine(bounds, words, cands, med)
        rows = []
        for k, (ci, pk, w, _) in enumerate(paras):
            a, b = bounds[k], bounds[k + 1]
            out = f'{VOICE}/s{ci:02d}_{pk:02d}.wav'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % a, '-i', wav,
                            '-t', '%.3f' % (b - a), '-ar', '24000', '-ac', '1', out], check=True)
            rows.append((f's{ci:02d}_{pk:02d}', round(b - a, 2), w, round(w / max(b - a, 0.01), 2)))
        rates = [r[3] for r in rows]
        bad = [r for r in rows if not (med * 0.62 < r[3] < med * 1.6)]
        print('part%02d dur=%.2f paras=%d rates %.2f..%.2f median %.2f outliers=%d' %
              (pn, D, len(paras), min(rates), max(rates), med, len(bad)))
        for r in bad:
            print('   OUTLIER', r)
        json.dump(rows, open(f'/downloads/l27p2/split-part{pn:02d}.json', 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
