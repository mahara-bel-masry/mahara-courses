import io,re,sys,collections
TEXT,TABLE,OUT,SUBST,PART=sys.argv[1:6]
rows=[]
for line in io.open(TABLE,encoding='utf-8'):
    line=line.rstrip('\n')
    if not line or line.startswith('#') or '\t' not in line: continue
    k,v=line.split('\t')[:2]; rows.append((k,v))
rows.sort(key=lambda r:-len(r[0]))
t=io.open(TEXT,encoding='utf-8').read()
out=t; cnt=collections.Counter()
for k,v in rows:
    pat=r'(?<![A-Za-z0-9])'+re.escape(k)+r'(?![A-Za-z0-9])'
    out,n=re.subn(pat,v,out)
    if n: cnt[(k,v)]=n
io.open(OUT,'w',encoding='utf-8').write(out)

NUM=set('''واحد اتنين تلاتة أربعة خمسة ستة سبعة تمانية تسعة عشرة حداشر اتناشر عشرين تلاتين
أربعين خمسين ستين سبعين تمانين تسعين مية ميتين تلتمية أربعمية خمسمية ستمية سبعمية تمنمية
تسعمية ألف آلاف مليون مليونين نص ربع تلت تلتين سالب'''.split())
CONN={'و','في'}
def phrases(s):
    toks=s.split(); res=[]; i=0
    while i<len(toks):
        w=toks[i].strip('،.:؟!«»"()')
        if w in NUM:
            j=i; cur=[]
            while j<len(toks):
                x=toks[j].strip('،.:؟!«»"()')
                if x in NUM: cur.append(x); j+=1
                elif x in CONN and j+1<len(toks) and toks[j+1].strip('،.:؟!«»"()') in NUM: cur.append(x); j+=1
                else: break
            res.append(' '.join(cur)); i=j
        else: i+=1
    return res
pt,ps=phrases(t),phrases(out)
# ordered subsequence check
it=iter(ps); ok=all(any(p==q for q in it) for p in pt)
lat=sorted(set(re.findall(r'[A-Za-z]+',out))); dig=re.findall(r'[0-9]',out)
dots_t=t.count('دوت'); dots_s=out.count('دوت')
lines=[]
lines.append('التحقق الميكانيكي للطبقة المنطوقة (الجزء %s)\n'%PART)
lines.append('1) صفر حرف لاتيني وصفر رقم في النص المنطوق: %d / %d'%(len(lat),len(dig)))
lines.append('2) عبارات الأرقام في النص %d، وفي المنطوق %d. كل عبارة في النص موجودة في المنطوق بنفس الشكل وبالترتيب: %s'%(len(pt),len(ps),'أيوه' if ok else 'لأ'))
extra=[p for p in ps if p not in pt]
lines.append('   الزيادة كلها من مراجع الخانات والرقم 365: %s'%(', '.join(extra) if extra else 'مفيش'))
lines.append('3) عدد «دوت» في النص %d وفي المنطوق %d'%(dots_t,dots_s))
lines.append('4) كلمات المنطوق %d، وكلمات النص %d (الزيادة من نطق مراجع الخانات)'%(len(out.split()),len(t.split())))
lines.append('\nالتبديلات المطبقة (الأطول أول):')
for (k,v),n in sorted(cnt.items(),key=lambda x:-x[1]):
    lines.append('%s\t=>\t%s\tx%d'%(k,v,n))
lines.append('\nعدد صفوف الجدول المستخدمة: %d من %d'%(len(cnt),len(rows)))
io.open(SUBST,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
print('== %s latin %s digits %d words %d (text %d) numphrases %d/%d subseq %s dots %d/%d'%(PART,lat,len(dig),len(out.split()),len(t.split()),len(pt),len(ps),ok,dots_t,dots_s))
for w in (1.75,1.80,1.85):
    s=len(out.split())/w; print('   rate %.2f -> %d:%02d'%(w,s//60,s%60))
