import json, os, re, sys
sys.path.insert(0,"/downloads/editorfmt")
from c2l3_cards import CARDS
from c2l1patch import CARD
TAG = "fc2l3"
DIR = "/downloads/genai-c2l3-assets"
L = "الكورس 2 - الدرس 3"
H = "إزاي تقسّم المستند صح"
VOICE = "/downloads/editorfmt/narr-c2l3"
MAP = json.load(open("/downloads/c2l3v/map.json"))
FIN = "/downloads/genai-c2l3-final"
A = DIR + "/assets"
os.makedirs(VOICE, exist_ok=True)
for k,p in MAP.items():
    ln = f"{VOICE}/{k}.wav"
    if os.path.lexists(ln): os.remove(ln)
    os.symlink(p, ln)
AF = {f: open(f"{A}/{f}",encoding="utf8").read().split("\n") for f in os.listdir(A)}
import textwrap
def _isar(s): return any('\u0600'<=c<='\u06ff' for c in s)
def _wrap(line):
    lim = 60 if _isar(line) else 100
    if len(line) <= lim: return [line]
    ind = len(line)-len(line.lstrip())
    out = textwrap.wrap(line.strip(), width=lim, break_long_words=False, break_on_hyphens=False, replace_whitespace=False, drop_whitespace=True)
    # keep inner column spacing as is: textwrap collapses nothing when replace_whitespace False
    return [out[0]] + ["    "+x for x in out[1:]]
WRAPPED = {}
def _wfile(f):
    # display copy: lines longer than the screen are wrapped; mapping orig line -> (start,end) rows in the copy
    if f in WRAPPED: return WRAPPED[f]
    rows=[]; mp=[]
    for ln in AF[f]:
        w=_wrap(ln); mp.append((len(rows)+1,len(rows)+len(w))); rows+=w
    name="display-"+f
    open(f"{A}/{name}","w",encoding="utf8").write("\n".join(rows))
    WRAPPED[f]=(name,mp,rows); return WRAPPED[f]
def locate(blk):
    for f,Ls in AF.items():
        if f.startswith("display-"): continue
        for i in range(len(Ls)-len(blk)+1):
            if Ls[i:i+len(blk)]==blk:
                a,b=i+1,i+len(blk)
                if any(len(_wrap(x))>1 for x in blk):
                    name,mp,rows=_wfile(f)
                    return name,mp[a-1][0],mp[b-1][1],True
                return f,a,b,False
    raise SystemExit("block not found: "+blk[0])
def paras(sec):
    t = open(f"{FIN}/genai-c2l3-p{sec:02d}.txt", encoding="utf8").read().strip()
    return [x for x in re.split(r"\n\s*\n", t) if x.strip()]
def split_frames(f,a,b):
    out=[]; s=a
    while s<=b:
        e=min(b,s+6); out.append((s,e)); s=e+1
    # avoid a tiny last frame
    if len(out)>1 and out[-1][1]-out[-1][0]<1:
        x=out.pop(); out[-1]=(out[-1][0],x[1])
    return out
TEXTS = []
for sec in range(1, 30):
    ps = paras(sec); ch = [len(p) for p in ps]
    cs = CARDS[sec]
    fences = {i for i,p in enumerate(ps) if p.startswith("```")}
    bounds = sorted({0,len(ps)} | {c[0] for c in cs} | fences | {i+1 for i in fences if i+1 < len(ps)})
    vis, words = [], []
    for x,y in zip(bounds, bounds[1:]):
        w = sum(ch[x:y])
        if x in fences:
            blk = ps[x].split("\n")[1:-1]
            f,a,b,wr = locate(blk)
            fr = split_frames(f,a,b)
            ttl = "السكربت المرفق" if f.endswith(".py") else "سجل تشغيل حقيقي"
            tl = b-a+1
            for k,(s,e) in enumerate(fr):
                cap = (f"من الملف المرفق: الجزء {k+1} من {len(fr)}" if len(fr)>1 else "من الملف المرفق") + (" - السطر الطويل اتقسم للعرض" if wr else "")
                vis.append(("code", f, (s,e), e-s+1, [], cap, None, ttl))
                words.append(max(1, int(round(w*(e-s+1)/tl))))
        else:
            c = [c for c in cs if c[0] <= x][-1]
            vis.append(("card", c[1], c[2])); words.append(max(1,w))
    TEXTS.append({"paras": vis, "words": words, "mp3": [f"p{sec:02d}.wav"]})
CH = [(j+1, j+1, 1) for j in range(len(TEXTS))]
