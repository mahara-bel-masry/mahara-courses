import json, os, subprocess, sys
sys.path.insert(0, '/downloads/editorfmt')
from PIL import Image, ImageDraw
from engine import BG, TXT, mtext, mtext_width
from edfmt import runs

G = '/downloads/l27p2-gate'
os.makedirs(G, exist_ok=True)
W, H = 1280, 720


def center(d, y, text, size, fill):
    r = runs(text)
    w = mtext_width(d, r, size)
    mtext(d, (W // 2 + w // 2, y), r, size, fill)


# thumbnail
im = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(im)
d.rectangle([0, 0, W, 8], fill=(255, 189, 46))
center(d, 250, 'حلقة الأحداث', 76, TXT)
center(d, 360, 'stack و task queue و microtask queue', 38, (200, 204, 214))
center(d, 440, 'الجزء 2 من 2', 44, (255, 189, 46))
center(d, 560, 'الكورس التاني - الدرس 27', 34, (150, 156, 170))
im.save(f'{G}/advjs-c2l27p2-thumbnail.png')

# chapters
ch = json.load(open('/downloads/editorfmt/chaptersl27p2m.json'))
lines = []
for n, t in ch:
    s = int(round(t))
    lines.append('%02d:%02d %s' % (s // 60, s % 60, n))
open(f'{G}/chapters-final.txt', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

# card timing log from cardtimer output
ct = json.load(open('/tmp/ct27.json'))
s = ct['summary']
out = ['card-timing.log | L27 P2 (course 2 lesson 27 part 2) | final body file',
       'frame change = ffmpeg scene detect (gt 0.002); onset = silencedetect silence_end (-35dB, 0.08s)',
       'delta = frame change - nearest onset; rule |delta| <= 0.6 s',
       '',
       'duration %.2f s | frame changes %d | measured %d | interp %d' %
       (s['duration'], s['frame_changes'], s['measured'], s['interp'])]
for key in ('all', 'first_60s', 'last_10pct'):
    v = s.get(key)
    if v:
        out.append('%-10s n=%d max_abs=%.2f mean_abs=%.2f worst_at=%.1f' %
                   (key, v['n'], v['max_abs'], v['mean_abs'], v['worst_at']))
open(f'{G}/card-timing.log', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
