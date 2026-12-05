#!/usr/bin/env python3
"""Re-place the boundaries around one paragraph of an L27 part using ASR.

usage: python3 fix27.py PART sSEC_PARA

Transcribes a window of +-25 s around the paragraph, matches the opening words of
the paragraph and of the next one, and moves the two boundaries onto those ASR
onsets. Rewrites the affected clips and prints the new rates.
"""
import json, os, re, subprocess, sys, difflib, importlib.util

AUD = '/downloads/l27p2/audio'
VOICE = '/downloads/l27p2/build/voice/l27'
STT = '/downloads/l27p2/stt'


def dur(p):
    return float(subprocess.check_output(
        ['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).strip())


def norm(s):
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s)
    return s.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا').replace('ة', 'ه').replace('ى', 'ي')


def sim(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def asr(wav, a, b, key):
    os.makedirs(STT, exist_ok=True)
    cc = f'{STT}/{key}.json'
    if os.path.exists(cc):
        return json.load(open(cc))
    from faster_whisper import WhisperModel
    model = WhisperModel('small', device='cpu', compute_type='int8')
    part = f'/tmp/win_{key}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.2f' % a, '-i', wav,
                    '-t', '%.2f' % (b - a), '-ar', '16000', '-ac', '1', part], check=True)
    segs, _ = model.transcribe(part, language='ar', word_timestamps=True, vad_filter=False, beam_size=1)
    words = [[round(w.start + a, 2), round(w.end + a, 2), w.word.strip()] for s in segs for w in s.words]
    json.dump(words, open(cc, 'w'), ensure_ascii=False)
    return words


def main():
    pn = int(sys.argv[1])
    target = sys.argv[2]
    spec = importlib.util.spec_from_file_location('spec', '/downloads/l27p2/build/spec_27p2.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    rows = json.load(open(f'/downloads/l27p2/split-part{pn:02d}.json'))
    names = [r[0] for r in rows]
    i = names.index(target)
    wav = f'{AUD}/part{pn:02d}.wav'
    D = dur(wav)
    starts = [0.0]
    for r in rows:
        starts.append(starts[-1] + r[1])
    # window around the paragraph
    a = max(0.0, starts[i] - 25)
    b = min(D, starts[i + 1] + 25)
    words = asr(wav, a, b, f'win{pn:02d}_{target}')
    paras = []
    for ci, t in enumerate(m.TEXTS, 1):
        if m.PART_OF[ci - 1] != pn:
            continue
        for k, line in enumerate(t['lines']):
            paras.append((ci, k + 1, line))
    idx = [n for n, (ci, k, _) in enumerate(paras) if f's{ci:02d}_{k:02d}' == target][0]
    for j in (idx,):
        if j >= len(paras):
            continue
        line = paras[j][2].split()
        best, bt, bi = 0.0, None, None
        for wi in range(len(words)):
            sc = sim(words[wi][2], line[0])
            if len(line) > 1 and wi + 1 < len(words):
                sc = max(sc, (sim(words[wi][2], line[0]) + sim(words[wi + 1][2], line[1])) / 2)
            if sc > best:
                best, bt, bi = sc, words[wi][0], wi
        name = f's{paras[j][0]:02d}_{paras[j][1]:02d}'
        if bt is None or best < 0.6:
            print('%-8s no match (best %.2f) keep %.2f' % (name, best, starts[j]))
            continue
        old = starts[j]
        if not (starts[j - 1] + 0.8 < bt - 0.05 < starts[j + 1] - 0.8):
            print('%-8s match outside span (%.2f) keep %.2f' % (name, bt, old))
            continue
        starts[j] = bt - 0.05
        print('%-8s %.2f -> %.2f (sim %.2f)' % (name, old, starts[j], best))
    # rewrite clips between idx-1 and idx+2
    for j in range(max(0, idx - 1), min(len(paras), idx + 1)):
        ci, k, line = paras[j]
        aa, bb = starts[j], starts[j + 1]
        out = f'{VOICE}/s{ci:02d}_{k:02d}.wav'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % aa, '-i', wav,
                        '-t', '%.3f' % (bb - aa), '-ar', '24000', '-ac', '1', out], check=True)
        w = len(line.split())
        print('  clip %-8s %.2fs %dw %.2f w/s' % (out.split('/')[-1], bb - aa, w, w / max(bb - aa, 0.01)))
    # update the split json
    new = []
    for j, r in enumerate(rows):
        new.append((r[0], round(starts[j + 1] - starts[j], 2), r[2], round(r[2] / max(starts[j + 1] - starts[j], 0.01), 2)))
    json.dump(new, open(f'/downloads/l27p2/split-part{pn:02d}.json', 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
