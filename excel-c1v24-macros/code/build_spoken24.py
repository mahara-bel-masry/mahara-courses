import io,re,sys
TEXT,TABLE,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
rows=[]
for line in io.open(TABLE,encoding='utf-8'):
    line=line.rstrip('\n')
    if not line or line.startswith('#') or '\t' not in line: continue
    k,v=line.split('\t')[:2]; rows.append((k,v))
rows.sort(key=lambda r:-len(r[0]))
t=io.open(TEXT,encoding='utf-8').read()
out=t
for k,v in rows:
    pat=r'(?<![A-Za-z0-9])'+re.escape(k)+r'(?![A-Za-z0-9])'
    out=re.sub(pat,v,out)
left=sorted(set(re.findall(r'[A-Za-z]+',out))); dig=re.findall(r'[0-9]',out)
io.open(OUT,'w',encoding='utf-8').write(out)
print('latin left:',left)
print('digits left:',len(dig))
print('chars',len(out),'words',len(out.split()))
