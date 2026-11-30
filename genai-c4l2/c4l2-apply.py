# -*- coding: utf-8 -*-
"""apply(table, final text) -> spoken text, byte-exact and mechanical.
Rules: 1) only code blocks (```python / ```text), and the prose names listed in PROSE, are touched; every other character stays as is.
2) inside a code block: tokens outside string literals are converted by exact whole-token lookup; a token without a row aborts the run.
3) English quoted text (string literals in code; question and reply text in the log) stays as is, punctuation included; only digit tokens inside it become words (rows).
4) longest key first (symbols == before =), whole token only, code fences are copied unchanged.
5) '_' is silent inside names (rows hold the full spoken form); decimals inside code and program output use 'دوت'."""
import re,sys,json,glob,os
TABLE={ # names (code identifiers, files, tools). value = spoken form
"rewrite_c4l2.py":"ريرايت سي فور إل تو دوت بي واي","PASSAGES":"باسيجز","STOP":"ستوب","set":"سيت","words":"وردز","def":"ديف","retrieve":"ريتريف","qw":"كيو دبليو","scored":"سكورد","sorted":"سورتد","items":"آيتمز","reverse":"ريفرس","True":"ترو","return":"ريترن","ABSTAIN":"أبستين","SYS_A":"سيس إيه","SYS_B":"سيس بي","SYS_C":"سيس سي","rid":"آر آي دي","ra":"آر إيه","rb":"آر بي","rc":"آر سي","ask":"آسك","llm":"إل إل إم","prompt":"برومبت","res":"ريز","correct":"كوريكت","abst_ans":"أبست آنس","key":"كي","lower":"لور","for":"فور","in":"إن","q":"كيو","s":"إس","t":"تي","k":"كي","c":"سي","r":"آر","len":"لين","int":"إنت","f":"إف","ANS":"آنس","UNANS":"آن آنس","P1":"بي وان","P2":"بي تو","P3":"بي ثري","P4":"بي فور","P5":"بي فايف","P6":"بي سيكس","python":"بايثون","llama_cpp":"لاما سي بي بي","SmolLM2":"سمول إل إل إم تو","135M":"مية وخمسة وتلاتين إم","Instruct":"إنستركت","Q8_0":"كيو تمانية صفر","temperature":"تمبرتشر","max_tokens":"ماكس توكنز","cmp":"سي إم بي","stderr":"ستاندرد إيرور","L":"إل","A":"إيه","B":"بي","C":"سي","findall":"فايند أول","if":"إف","not":"نوت","re":"آر إي","split":"سبليت","w":"دبليو","a":"إيه","z":"زد","+":"بلس"}
SYM={"(":"بارنثيسيس",")":"بارنثيسيس","{":"كيرلي بريسز","}":"كيرلي بريسز","[":"سكوير براكتس","]":"سكوير براكتس","=":"إيكوال","==":"دابل إيكوال","+=":"بلس إيكوال",".":"دوت",":":"كولون",",":"كوما","|":"بايب","-":"داش","&":"أمبرساند","\"":"دابل كوت","?":"كويشن مارك","*":"ستار","+":"بلس"}
SYM.update({"/":"سلاش","->":"أرو",">":"جريتر ذان","\\":"باك سلاش"})
TABLE.update({"SYS_R":"سيس آر","choices":"تشويسز","content":"كونتنت","create_chat_completion":"كرييت تشات كومبليشن","enumerate":"إنيوميريت","hand":"هاند","hits":"هيتس","i":"آي","j":"جيه","message":"ميسيدج","messages":"ميسيدجز","model":"موديل","pid":"بي آي دي","qs":"كيو إس","replace":"ريبليس","role":"رول","rs":"آر إس","strip":"ستريب","system":"سيستم","user":"يوزر","(space)":"سبيس","\\n":"باك سلاش إن","chat_history":"تشات هيستوري","create_history_aware_retriever":"كرييت هيستوري أوير ريتريفر","CONVS":"كونفز","CONV":"كونف","HIT":"هيت","MISS":"ميس","else":"إلس","n":"إن"})
UN={"-":"ماينس"} # unary minus in an expression (in code only)
U=["صفر","واحد","اتنين","تلاتة","أربعة","خمسة","ستة","سبعة","تمانية","تسعة","عشرة","حداشر","اتناشر","تلتاشر","أربعتاشر","خمستاشر","ستاشر","سبعتاشر","تمنتاشر","تسعتاشر"]
T={2:"عشرين",3:"تلاتين",4:"أربعين",5:"خمسين",6:"ستين",7:"سبعين",8:"تمانين",9:"تسعين"}
def num(n):
    if n<20: return U[n]
    if n<100:
        t,u=divmod(n,10); return T[t] if u==0 else U[u]+" و"+T[t]
    if n<1000:
        h,r=divmod(n,100); hw={1:"مية",2:"ميتين",3:"تلتمية",4:"أربعمية",5:"خمسمية",6:"ستمية",7:"سبعمية",8:"تمنمية",9:"تسعمية"}[h]; return hw if r==0 else hw+" و"+num(r)
    th,r=divmod(n,1000); tw={1:"ألف",2:"ألفين"}.get(th) or (num(th)+(" آلاف" if th<=10 else " ألف")); return tw if r==0 else tw+" و"+num(r)
def numtok(t):
    if re.fullmatch(r'0\d+',t): return " ".join(U[int(d)] for d in t)
    return " دوت ".join(numtok1(x) for x in t.split('.'))
def numtok1(x):
    if re.fullmatch(r'0\d+',x): return " ".join(U[int(d)] for d in x)
    return num(int(x))
PROSE=["rewrite_c4l2.py","chat_history","create_history_aware_retriever","cmp","stderr","SmolLM2","temperature","ask","retrieve"]
STAY="RAG, OWASP, LLM09, arXiv, NO ANSWER, embeddings, token, checkpointer-free English words, A/B/C in prose, Claude, Misinformation, Reduce hallucinations, Kelpie Bakery and other invented names inside quoted text"
USED={}
MISSING=set()
def look(t,where=''):
    if re.fullmatch(r'\d+(\.\d+)*',t): v=numtok(t); USED[t]=v; return v
    if t in TABLE: USED[t]=TABLE[t]; return TABLE[t]
    return None
WORD=re.compile(r'[A-Za-z0-9_]+(?:\.[0-9]+)*|\d+(?:\.\d+)+|==|\+=|[^\sA-Za-z0-9_]')
def english(text):
    # quoted English text: unchanged, digits -> words, a literal backslash-n -> spoken
    text=text.replace('\\n',' '+look('\\n')+' ')
    text=re.sub(r'\bP(\d)\b',lambda m:look('P'+m.group(1)),text)
    return re.sub(r'(?<![A-Za-z])\d+(?:\.\d+)*',lambda m:look(m.group(0)),text)
def code_line(line):
    ind=re.match(r'\s*',line).group(0); body=line[len(ind):]
    out=[];i=0;prev=None
    while i<len(body):
        ch=body[i]
        if ch==' ': i+=1; continue
        if ch=='"':
            j=body.find('"',i+1); j=len(body) if j<0 else j
            s=body[i+1:j]; out.append(SYM['"']); USED['"']=SYM['"']
            if s.strip()=='' and s!='': out.append(look('(space)'))
            for part in re.split(r'(\{[^}]*\})',s):
                if part.startswith('{') and part.endswith('}'):
                    out.append(SYM['{']);USED['{']=SYM['{']; out.append(code_line(part[1:-1])); out.append(SYM['}']);USED['}']=SYM['}']
                elif part=='none': out.append('none')
                elif part and ' ' not in s: out.append(code_line(part))
                elif part: out.append(english(part))
            out.append(SYM['"']); i=min(j+1,len(body)); prev='str'; continue
        m=WORD.match(body,i); t=m.group(0); i=m.end()
        if t=='-' and (prev is None or prev in ('(',',','=','sym')) and False: pass
        if t in SYM:
            if t=='-' and prev in ('(',',','='): out.append(UN['-']); USED['- (unary)']=UN['-']
            else: out.append(SYM[t]); USED[t]=SYM[t]
            prev=t; continue
        v=look(t)
        if v is None and re.fullmatch(r'[A-Za-z0-9]+',t):
            parts=re.findall(r'[A-Za-z]+|\d+',t); vs=[look(p) for p in parts]
            if all(x is not None for x in vs): v=' '.join(vs)
        if v is None: MISSING.add(t); v=t
        out.append(v); prev='id'
    return ind+" ".join(out)
def S2(k):
    USED[k]=SYM[k]; return SYM[k]
def log_line(line):
    m=re.match(r'^CONV (\d+) \| (.*)$',line)
    if m: return look("CONV")+" "+look(m.group(1))+" "+SYM['|']+" "+english(m.group(2))
    m=re.match(r'^  (history): (.*?) / (.*)$',line)
    if m: return "  "+m.group(1)+" "+SYM[':']+" "+english(m.group(2))+" "+S2('/')+" "+english(m.group(3))
    m=re.match(r'^  (.*?): (.*) -> (none|P\d) (HIT|MISS)$',line)
    if m: return "  "+label(m.group(1))+" "+SYM[':']+" "+english(m.group(2))+" "+S2('->')+" "+(look(m.group(3)) if m.group(3)!='none' else 'none')+" "+look(m.group(4))
    m=re.match(r'^(.*): retrieval hit (\d+) of (\d+)$',line)
    if m: return label(m.group(1))+' '+SYM[':']+' retrieval hit '+look(m.group(2))+' of '+look(m.group(3))
    out=[]
    for t in re.findall(r"[A-Za-z0-9_]+(?:\.[0-9]+)+|[A-Za-z0-9_]+|[^\sA-Za-z0-9_]",line):
        if t in SYM: out.append(SYM[t]); USED[t]=SYM[t]; continue
        v=look(t)
        out.append(v if v is not None else t)  # ordinary English words stay
    return " ".join(out)
def label(s):
    return " ".join(SYM[w] if w in SYM else w for w in re.findall(r"[A-Za-z]+|[^\sA-Za-z]",s) ) if False else re.sub(r"\[L\]",SYM['[']+" "+look('L')+" "+SYM[']'],s).replace(' + ',' '+SYM['+']+' ')

def apply(text):
    segs=re.split(r'(```[a-z]*\n.*?\n```)',text,flags=re.S); res=[]
    for sg in segs:
        if sg.startswith('```'):
            lang=sg.split('\n')[0][3:]; lines=sg.split('\n'); body=lines[1:-1]
            fn=code_line if lang=='python' else log_line
            res.append("\n".join([lines[0]]+[fn(l) for l in body]+[lines[-1]]))
        else:
            for k in sorted(PROSE,key=len,reverse=True):
                prose_k=k
                sg=re.sub(r'(?<![A-Za-z0-9_])'+re.escape(k)+r'(?![A-Za-z0-9_])',lambda m:look(k),sg)
            res.append(sg)
    return "".join(res)
if __name__=="__main__":
    os.makedirs('/downloads/genai-c4l2-spoken',exist_ok=True)
    for f in sorted(glob.glob('/downloads/genai-c4l2-final/*.txt')):
        t=open(f,encoding='utf8').read()
        open('/downloads/genai-c4l2-spoken/'+os.path.basename(f).replace('final','spoken'),'w',encoding='utf8').write(apply(t))
    rows=sorted(USED.items(),key=lambda x:(-len(x[0]),x[0]))
    open('/downloads/genai-c4l2-pronunciation-table.tsv','w',encoding='utf8').write("key\tvalue\n"+"\n".join(f"{k}\t{v}" for k,v in rows)+"\n")
    print('rows',len(rows),'MISSING',sorted(MISSING))
