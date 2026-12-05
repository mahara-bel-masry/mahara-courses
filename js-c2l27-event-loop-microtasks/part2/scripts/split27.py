#!/usr/bin/env python3
"""Split one delivered L27 part into one clip per paragraph, using ASR word times.

usage: python3 split27.py PART [PART...]

For each part: concat a+b, cut into ~100 s chunks, transcribe each chunk with
faster-whisper (word timestamps, cached under stt/), then place every paragraph
boundary on the ASR onset of that paragraph's opening words. Boundaries whose
opening words cannot be matched stay on the word-share estimate, and the script
prints the words-per-second of every paragraph so outliers are visible.
"""
import glob, json, os, re, subprocess, sys, statistics, difflib, importlib.util

AUD = '/downloads/l27p2/audio'
STT = '/downloads/l27p2/stt'
VOICE = '/downloads/l27p2/build/voice/l27'
CHUNK = 75.0


def dur(p):
    return float(subprocess.check_output(
        ['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).strip())


def asr_words(wav, key):
    os.makedirs(STT, exist_ok=True)
    from faster_whisper import WhisperModel
    model = None
    D = dur(wav)
    words = []
    n = int(D // CHUNK) + 1
    for i in range(n):
        a = i * CHUNK
        if a >= D - 1:
            break
        cc = f'{STT}/{key}_c{i}.json'
        if os.path.exists(cc):
            chunk = json.load(open(cc))
        else:
            if model is None:
                model = WhisperModel('small', device='cpu', compute_type='int8')
            part = f'/tmp/ch_{key}_{i}.wav'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.2f' % a, '-i', wav,
                            '-t', '%.2f' % CHUNK, '-ar', '16000', '-ac', '1', part], check=True)
            segs, _ = model.transcribe(part, language='ar', word_timestamps=True, vad_filter=False)
            chunk = [[round(w.start + a, 2), round(w.end + a, 2), w.word.strip()]
                     for s in segs for w in s.words]
            json.dump(chunk, open(cc, 'w'), ensure_ascii=False)
        words.extend(chunk)
    return words


def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s)
    return s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ة', 'ه').replace('ى', 'ي')


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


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
        words = asr_words(wav, f'part{pn:02d}')
        tot = sum(p[2] for p in paras)
        cum, prior = 0, []
        for ci, pk, w, _ in paras[:-1]:
            cum += w
            prior.append(D * cum / tot)
        bounds = [0.0]
        cursor, matched = 0, 0
        for k in range(1, len(paras)):
            line = paras[k][3].split()
            best, bt, bi = 0.0, None, None
            lo, hi = max(0, cursor - 4), min(len(words), cursor + 90)
            for i in range(lo, hi):
                sc = sim(words[i][2], line[0])
                if len(line) > 1 and i + 1 < len(words):
                    sc = max(sc, (sim(words[i][2], line[0]) + sim(words[i + 1][2], line[1])) / 2)
                if sc > best:
                    best, bt, bi = sc, words[i][0], i
            if bt is not None and best >= 0.62 and abs(bt - prior[k - 1]) < 30:
                bounds.append(max(bt - 0.05, bounds[-1] + 0.3))
                cursor = bi
                matched += 1
            else:
                bounds.append(max(prior[k - 1], bounds[-1] + 0.3))
        bounds.append(D)
        rows = []
        for k, (ci, pk, w, _) in enumerate(paras):
            a, b = bounds[k], bounds[k + 1]
            out = f'{VOICE}/s{ci:02d}_{pk:02d}.wav'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % a, '-i', wav,
                            '-t', '%.3f' % (b - a), '-ar', '24000', '-ac', '1', out], check=True)
            rows.append((f's{ci:02d}_{pk:02d}', round(b - a, 2), w, round(w / max(b - a, 0.01), 2)))
        rates = [r[3] for r in rows]
        med = statistics.median(rates)
        bad = [r for r in rows if not (med * 0.6 < r[3] < med * 1.6)]
        print('part%02d dur=%.2f paras=%d matched=%d/%d rates %.2f..%.2f median %.2f' %
              (pn, D, len(paras), matched, len(paras) - 1, min(rates), max(rates), med))
        for r in bad:
            print('   OUTLIER', r)
        json.dump(rows, open(f'/downloads/l27p2/split-part{pn:02d}.json', 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
