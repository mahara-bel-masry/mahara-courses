import re,json,sys,glob,os
T=json.load(open('/downloads/fe-c1l4/pron_table_fe14.json'))
TOK=re.compile(r'(?<![A-Za-z0-9_\-])\.?[A-Za-z][A-Za-z0-9_.\-/]*')
def tok(m):
    s=m.group(0); tail=''
    while s and s[-1] in '.-/' : tail=s[-1]+tail; s=s[:-1]
    return T.get(s,s)+tail if s in T else m.group(0)
KEEP=['Initialized empty Git repository','Add index page','Add notes','Ignore node_modules','nothing to commit, working tree clean']
PH=[k for k in T if ' ' in k]
SPLIT=re.compile(r'("[^"]*"|'+'|'.join(re.escape(k) for k in KEEP)+r')')
def apply(t):
    t=re.sub('|'.join(re.escape(k) for k in PH),lambda m:'\x00'+str(PH.index(m.group(0)))+'\x00',t) if PH else t
    parts=SPLIT.split(t)
    o=''.join(p if i%2 else TOK.sub(tok,p) for i,p in enumerate(parts))
    return re.sub('\x00(\\d+)\x00',lambda m:T[PH[int(m.group(1))]],o)
if __name__=='__main__':
    src,dst=sys.argv[1:3]; os.makedirs(dst,exist_ok=True); left={}
    for f in sorted(glob.glob(src+'/fe-c1l4-p*.txt')):
        t=open(f).read(); o=apply(t); open(os.path.join(dst,os.path.basename(f)),'w').write(o)
        for p in re.split(r'("[^"]*")',o)[::2]:
            for m in re.findall(r'[A-Za-z][A-Za-z0-9_.\-/]*',p): left[m]=left.get(m,0)+1
    print(sorted(left.items(),key=lambda x:-x[1]))
