import re,json,sys,glob,os
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pron_table_fe00.json')))
# rules: whole tokens only, longest key first, spoken layer only, skip text inside straight double quotes
KEYS=sorted(T,key=len,reverse=True)
RX=re.compile(r'(?<![A-Za-z0-9_])('+'|'.join(re.escape(k) for k in KEYS)+r')(?![A-Za-z0-9_])')
def apply(t):
    parts=re.split(r'("[^"]*")',t)
    return ''.join(p if i%2 else RX.sub(lambda m:T[m.group(1)],p) for i,p in enumerate(parts))
if __name__=='__main__':
    for f in sys.argv[1:]:
        o=apply(open(f).read()); open(f.replace('.txt','.spoken.txt'),'w').write(o)
