import sys
sys.path.insert(0, '/downloads/editorfmt')
from PIL import Image, ImageDraw
from engine import BG, TXT, mtext, mtext_width
from edfmt import runs

W, H = 1280, 720
GOLD = (255, 189, 46)
GREY = (200, 204, 214)


def make(path, title, sub, part, course):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 8], fill=GOLD)

    def center(y, text, size, fill, bold=False):
        r = runs(text)
        w = mtext_width(d, r, size, bold)
        mtext(d, (W // 2 + w // 2, y), r, size, fill, bold=bold)

    center(242, title, 78, TXT, bold=True)
    center(363, sub, 38, TXT)
    center(443, part, 44, GOLD, bold=True)
    center(562, course, 34, GREY)
    im.save(path)
    return im


if __name__ == '__main__':
    p = sys.argv[1]
    im = make(p, sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    px = im.convert('RGB').load()
    rows = [sum(1 for x in range(0, W, 2) if px[x, y] != BG) for y in range(H)]
    inb = False
    for y, v in enumerate(rows):
        if v > 0 and not inb:
            st = y; inb = True
        if v == 0 and inb:
            print('band', st, y - 1, 'h', y - st); inb = False
    if inb:
        print('band', st, H - 1)
    print('saved', p)
