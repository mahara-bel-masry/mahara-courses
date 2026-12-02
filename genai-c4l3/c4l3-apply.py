# -*- coding: utf-8 -*-
"""apply(table, final text) -> spoken text, byte-exact and mechanical.
Rules: 1) only code blocks (```python / ```text), and the prose names listed in PROSE, are touched; every other character stays as is.
2) inside a code block: tokens outside string literals are converted by exact whole-token lookup; a token without a row aborts the run.
3) English quoted text (string literals in code; question and reply text in the log) stays as is, punctuation included; only digit tokens inside it become words (rows).
4) longest key first (symbols == before =), whole token only, code fences are copied unchanged.
5) '_' is silent inside names (rows hold the full spoken form); decimals inside code and program output use 'دوت'."""
import re,sys,json,glob,os
TABLE={ # names (code identifiers, files, tools). value = spoken form
"cost_arith_c4l7.py":"كوست أريث سي فور إل ثري دوت بي واي","cost_timing_c4l7.py":"كوست تايمنج سي فور إل ثري دوت بي واي","PASSAGES":"باسيجز","STOP":"ستوب","set":"سيت","words":"وردز","def":"ديف","retrieve":"ريتريف","qw":"كيو دبليو","scored":"سكورد","sorted":"سورتد","items":"آيتمز","reverse":"ريفرس","True":"ترو","return":"ريترن","ABSTAIN":"أبستين","SYS_A":"سيس إيه","SYS_B":"سيس بي","SYS_C":"سيس سي","rid":"آر آي دي","ra":"آر إيه","rb":"آر بي","rc":"آر سي","ask":"آسك","llm":"إل إل إم","prompt":"برومبت","res":"ريز","correct":"كوريكت","abst_ans":"أبست آنس","key":"كي","lower":"لور","for":"فور","in":"إن","q":"كيو","s":"إس","t":"تي","k":"كي","c":"سي","r":"آر","len":"لين","int":"إنت","f":"إف","ANS":"آنس","UNANS":"آن آنس","P1":"بي وان","P2":"بي تو","P3":"بي ثري","P4":"بي فور","P5":"بي فايف","P6":"بي سيكس","python":"بايثون","llama_cpp":"لاما سي بي بي","SmolLM2":"سمول إل إل إم تو","135M":"مية وخمسة وتلاتين إم","Instruct":"إنستركت","Q8_0":"كيو تمانية صفر","temperature":"تمبرتشر","max_tokens":"ماكس توكنز","cmp":"سي إم بي","stderr":"ستاندرد إيرور","L":"إل","A":"إيه","B":"بي","C":"سي","findall":"فايند أول","if":"إف","not":"نوت","re":"آر إي","split":"سبليت","w":"دبليو","a":"إيه","z":"زد","+":"بلس"}
SYM={"(":"بارنثيسيس",")":"بارنثيسيس","{":"كيرلي بريسز","}":"كيرلي بريسز","[":"سكوير براكتس","]":"سكوير براكتس","=":"إيكوال","==":"دابل إيكوال","+=":"بلس إيكوال",".":"دوت",":":"كولون",",":"كوما","|":"بايب","-":"داش","&":"أمبرساند","\"":"دابل كوت","?":"كويشن مارك","*":"ستار","+":"بلس"}
SYM.update({"'":"سينجل كوت","::":"كولون كولون","@":"آت","%":"بيرسنت","**":"ستار ستار",";":"سيمي كولون","/":"سلاش","->":"أرو",">":"جريتر ذان","\\":"باك سلاش"})
TABLE.update({"POLICY":"بوليسي","QUESTIONS":"كويستشنز","READ":"ريد","WRITE":"رايت","cached":"كاشد","call":"كول","cold":"كولد","create_completion":"كرييت كومبليشن","float":"فلوت","no_cache":"نو كاش","perf_counter":"بيرف كاونتر","reset":"ريسيت","time":"تايم","warm":"وورم","False":"فولس","SYS_R":"سيس آر","choices":"تشويسز","content":"كونتنت","create_chat_completion":"كرييت تشات كومبليشن","enumerate":"إنيوميريت","hand":"هاند","hits":"هيتس","i":"آي","j":"جيه","message":"ميسيدج","messages":"ميسيدجز","model":"موديل","pid":"بي آي دي","qs":"كيو إس","replace":"ريبليس","role":"رول","rs":"آر إس","strip":"ستريب","system":"سيستم","user":"يوزر","(space)":"سبيس","\\n":"باك سلاش إن","chat_history":"تشات هيستوري","create_history_aware_retriever":"كرييت هيستوري أوير ريتريفر","CONVS":"كونفز","CONV":"كونف","HIT":"هيت","MISS":"ميس","else":"إلس","n":"إن"})
TABLE.update({'CASES': 'كيسيز', 'DOCS': 'دوكس', 'DOCS_EDITED': 'دوكس إيديتد', 'DOCS_GOOD': 'دوكس جود', 'DOCS_VARIANT': 'دوكس فارييانت', 'E': 'إي', 'GOLDEN': 'جولدن', 'Golden': 'جولدن', 'KNOWN_WEAK': 'نون ويك', 'MODEL': 'موديل', 'MiniLM': 'ميني إل إم', 'SentenceTransformer': 'سينتنس ترانسفورمر', 'T': 'تي', 'actions': 'أكشنز', 'argmax': 'آرج ماكس', 'assert': 'أسيرت', 'checkout': 'تشيك أوت', 'edited': 'إيديتد', 'encode': 'إنكود', 'environ': 'إنفيرون', 'g': 'جي', 'get': 'جيت', 'gold': 'جولد', 'got': 'جوت', 'id': 'آي دي', 'install': 'إنستول', 'jobs': 'جوبز', 'latest': 'ليتست', 'list': 'ليست', 'mark': 'مارك', 'marks': 'ماركس', 'multilingual': 'مالتي لينجوال', 'name': 'نيم', 'normalize_embeddings': 'نورمالايز إمبيدينجز', 'np': 'إن بي', 'on': 'أون', 'os': 'أو إس', 'param': 'بارام', 'parametrize': 'بارامتريز', 'paraphrase': 'بارافريز', 'pip': 'بيب', 'push': 'بوش', 'py': 'بي واي', 'pytest': 'باي تيست', 'question': 'كويسشن', 'reason': 'ريزن', 'round': 'راوند', 'run': 'رن', 'runs': 'رنز', 'scores': 'سكورز', 'sentence': 'سينتنس', 'setup': 'سيت أب', 'steps': 'ستيبس', 'strict': 'ستريكت', 'test': 'تيست', 'test_gold_is_first': 'تيست جولد إز فيرست', 'test_golden_c4l7': 'تيست جولدن سي فور إل فور', 'tests': 'تيستس', 'transformers': 'ترانسفورمرز', 'ubuntu': 'أوبونتو', 'uses': 'يوزز', 'v': 'في', 'version': 'فيرجن', 'with': 'ويذ', 'xfail': 'إكس فيل', 'XFAIL': 'إكس فيل', 'XPASS': 'إكس باس', 'PASSED': 'باسد', 'FAILED': 'فيلد', 'docs_c4l7': 'دوكس سي فور إل فور', 'workflow_c4l7.yml': 'ووركفلو سي فور إل فور دوت واي إم إل', 'docs_c4l7.py': 'دوكس سي فور إل فور دوت بي واي', 'test_golden_c4l7.py': 'تيست جولدن سي فور إل فور دوت بي واي', 'q1': 'كيو وان', 'q2': 'كيو تو', 'q3': 'كيو ثري', 'q4': 'كيو فور', 'q5': 'كيو فايف', 'q6': 'كيو سيكس', 'import': 'إمبورت', 'from': 'فروم', 'as': 'آز', 'array': 'أراي'})
TABLE.update({"AssertionError":"أسيرشن إيرور"})
TABLE.update({"runxfail":"ران إكس فيل","baseline":"بيسلاين","zip":"زيب","assert":"أسيرت"})
TABLE.update({'BaseCallbackHandler': 'بيز كول باك هاندلر', 'None': 'نون', 'RunnableLambda': 'رانابل لامدا', 'Trace': 'تريس', 'ValueError': 'فاليو إيرور', '__init__': 'إنيت', '__name__': 'نيم', '_end': 'إند', 'append': 'أبيند', 'best': 'بيست', 'build_prompt': 'بيلد برومبت', 'chain': 'تشين', 'class': 'كلاس', 'd': 'دي', 'error': 'إيرور', 'generate': 'جنريت', 'inputs': 'إنبتس', 'is': 'إز', 'kv': 'كيه في', 'kwargs': 'كي ووردز', 'lambda': 'لامدا', 'make_generate': 'ميك جنريت', 'max': 'ماكس', 'names': 'نيمز', 'ok': 'أوكيه', 'on_chain_end': 'أون تشين إند', 'on_chain_error': 'أون تشين إيرور', 'on_chain_start': 'أون تشين ستارت', 'outputs': 'أوتبتس', 'parent': 'بيرنت', 'parent_run_id': 'بيرنت ران آي دي', 'raise': 'ريز', 'root': 'روت', 'rows': 'روز', 'run_id': 'ران آي دي', 'self': 'سيلف', 'serialized': 'سيريالايزد', 'status': 'ستاتس', 'type': 'تايب', 'step': 'ستيب', 'ms': 'ميلي ثانية', 'RunnableSequence': 'رانابل سيكوانس', 'raise_error': 'ريز إيرور', 'False': 'فولس', 'trace_c4l7.py': 'تريس سي فور إل فايف دوت بي واي'})
TABLE.update({'Dina': 'دينا', 'EMAIL': 'إيميل', 'ID': 'آي دي', 'NID': 'إن آي دي', 'NOT_PII': 'نوت بي آي آي', 'PHONE': 'فون', 'RULES': 'رولز', 'Rami': 'رامي', '_': 'أندرسكور', 'adel': 'عادل', 'b': 'بي', 'com': 'كوم', 'compile': 'كومبايل', 'example': 'إجزامبل', 'mona': 'منى', 'redact': 'ريداكت', 'rx': 'آر إكس', 'sub': 'ساب', 'tag': 'تاج'})
TABLE.update({"pii_c4l7.py":"بي آي آي سي فور إل سيكس دوت بي واي"})
TABLE.update({"ROWS":"روز","add":"أد","and":"أند","before":"بيفور","changed":"تشينجد","clean":"كلين","ds":"دي إس","filter":"فيلتر","keep_idx":"كيب آي دي إكس","kept":"كيبت","log":"لوج","map":"ماب","or":"أور","seen":"سين","select":"سيليكت","sum":"سَم"})
SYM.update({"!":"إكسكليميشن مارك"})
TABLE.update({"6 شهور":"ستة شهور"})
TABLE.update({"CLEAN":"كلين","ev":"إي في","ev_q":"إي في كيو","parts":"بارتس","remove_columns":"ريموف كولامز","seed":"سيد","test_size":"تست سايز","tr_q":"تي آر كيو","train":"ترين","train_test_split":"ترين تست سبليت"})
TABLE.update({"5e":"خمسة إي","AdamW":"آدم دابليو","HELD":"هيلد","LoraConfig":"لورا كونفيج","backward":"باك وورد","enc":"إنك","eval":"إيفال","get_peft_model":"جيت بيفت موديل","h":"إتش","held":"هيلد","item":"آيتم","l":"إل","labels":"ليبلز","lora_alpha":"لورا ألفا","lora_dropout":"لورا دروب أوت","loss":"لوس","lr":"إل آر","numel":"نيوميل","opt":"أوبت","optim":"أوبتيم","p":"بي","parameters":"باراميترز","range":"رينج","requires_grad":"ريكوايرز جراد","target_modules":"تارجت موديولز","task_type":"تاسك تايب","tok":"توك","torch":"تورش","total":"توتال","trainable":"تريينابل","zero_grad":"زيرو جراد"})
SYM.update({"<":"ليس ذان"})
TABLE.update({"lora_c6l39.py":"لورا سي فايف إل ثري ون دوت بي واي","SmolLM2-135M-Instruct":"سمول إل إم اتنين داش واحد تلاتة خمسة إم داش إنستراكت","peft":"بيفت","arXiv":"أركايف","PyPI":"باي باي آي","Apache":"أباتشي","q_proj":"كيو بروج","v_proj":"في بروج"})
TABLE.update({"DIR":"دير","FILES":"فايلز","Llama":"لاما","PROMPT":"برومبت","dt":"دي تي","getsize":"جيت سايز","model_path":"موديل باث","n_ctx":"إن سي تي إكس","path":"باث","size":"سايز","verbose":"فيربوس","quant_c6l39.py":"كوانت سي فايف إل ثري تو دوت بي واي","llama-cpp-python":"لاما سي بي بي بايثون","SmolLM2-135M-Instruct-Q8_0.gguf":"سمول إل إم اتنين داش واحد تلاتة خمسة إم داش إنستراكت داش كيو تمانية صفر دوت جي جي يو إف","SmolLM2-135M-Instruct-Q4_K_M.gguf":"سمول إل إم اتنين داش واحد تلاتة خمسة إم داش إنستراكت داش كيو أربعة كيه إم دوت جي جي يو إف","GGUF":"جي جي يو إف","Q8_0":"كيو تمانية صفر","Q4_K_M":"كيو أربعة كيه إم","Q4_K":"كيو أربعة كيه","MIT":"إم آي تي"})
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
    if re.fullmatch(r'[1-9]\d{2,}',t): return " ".join(U[int(d)] for d in t)
    ps=t.split('.')
    return " دوت ".join([(" ".join(U[int(d)] for d in ps[0]) if len(ps)>1 and len(ps[0])>=3 else numtok1(ps[0]))]+[(" ".join(U[int(d)] for d in x) if len(x)>=3 else numtok1(x)) for x in ps[1:]])
def numtok1(x):
    if re.fullmatch(r'0\d+',x): return " ".join(U[int(d)] for d in x)
    return num(int(x))
PROSE=["stderr","6 شهور"]
TABLE.update({"smoke-hybrid-sweep-v2-run1.log":"سموك هايبرد سويب في تو ران وان دوت لوج","smoke-lora-beforeafter-3steps.log":"سموك لورا بيفور أفتر ثري ستيبس دوت لوج","smoke-lora-beforeafter.log":"سموك لورا بيفور أفتر دوت لوج","smoke-costarith-c4l3-run1.log":"سموك كوست أريث سي فور إل ثري ران وان دوت لوج","Optimizing LLM Accuracy":"أوبتيمايزنج إل إل إم أكيوراسي","RAG":"راج","CPU":"سي بي يو","LoRA":"لورا","ORD":"أو آر دي","LLM":"إل إل إم","OpenAI":"أوبن إيه آي"})
PROSE=PROSE+["smoke-hybrid-sweep-v2-run1.log","smoke-lora-beforeafter-3steps.log","smoke-lora-beforeafter.log","smoke-costarith-c4l3-run1.log","Optimizing LLM Accuracy","RAG","CPU","LoRA","ORD","LLM","OpenAI"]
PROSE=PROSE+["lora_c6l39.py","SmolLM2-135M-Instruct","peft","arXiv","PyPI","Apache","AdamW","lora_alpha","requires_grad","backward","q_proj","v_proj"]
PROSE=PROSE+["quant_c6l39.py","llama-cpp-python","SmolLM2-135M-Instruct-Q8_0.gguf","SmolLM2-135M-Instruct-Q4_K_M.gguf","GGUF","Q8_0","Q4_K_M","Q4_K","MIT"]
TABLE.update({"SmolLM2-135M-Instruct-Q8_0.gguf":TABLE["SmolLM2-135M-Instruct"]+" داش "+TABLE["Q8_0"]+" دوت جي جي يو إف","SmolLM2-135M-Instruct-Q4_K_M.gguf":TABLE["SmolLM2-135M-Instruct"]+" داش "+TABLE["Q4_K_M"]+" دوت جي جي يو إف"})
FNS=["SmolLM2-135M-Instruct-Q8_0.gguf","SmolLM2-135M-Instruct-Q4_K_M.gguf"]
TABLE.update({"Draw":"درو","Image":"إيميدج","ImageDraw":"إيميدج درو","ViTForImageClassification":"في آي تي فور إيميدج كلاسيفيكيشن","ViTImageProcessor":"في آي تي إيميدج بروسيسور","config":"كونفيج","fill":"فيل","from_pretrained":"فروم بري تريند","gradient":"جرادينت","id2label":"آي دي تو ليبل","images":"إيميدجز","img":"آي إم جي","indices":"إنديسيز","join":"جوين","logits":"لوجتس","make_images":"ميك إيميدجز","new":"نيو","no_grad":"نو جراد","probs":"بروبس","proc":"بروك","putdata":"بوت داتا","rectangle":"ركتانجل","red":"ريد","return_tensors":"ريترن تينسورز","softmax":"سوفت ماكس","square":"سكوير","stripes":"سترايبس","top":"توب","topk":"توب كيه","values":"فاليوز","white":"وايت","x":"إكس","y":"واي"})
TABLE.update({"vit_c6l39.py":"فيت سي فايف إل ثري ثري دوت بي واي","HF_HUB_OFFLINE":"إتش إف هاب أوف لاين","genai-c6l39-audio-provenance.txt":"جين إيه آي سي فايف إل ثري فور أوديو بروفيننس دوت تي إكس تي","genai-c6l39-run-commands.txt":"جين إيه آي سي فايف إل ثري ثري ران كوماندز دوت تي إكس تي","google/vit-base-patch16-224":"جوجل سلاش في آي تي داش بيس داش باتش ستاشر داش اتنين اتنين أربعة"})
PROSE=PROSE+["vit_c6l39.py","genai-c6l39-run-commands.txt","HF_HUB_OFFLINE","google/vit-base-patch16-224"]
FNS=FNS+["google/vit-base-patch16-224"]
TABLE.update({"REF_AR":"ريف إيه آر","ar":"إيه آر","cur":"كير","e":"إي","en":"إن","fp":"إف بي","hyp":"هيب","language":"لانجويدج","load_model":"لود موديل","m":"إم","min":"مين","prev":"بريف","ref":"ريف","transcribe":"ترانسكرايب","wer":"دابليو إي آر","whisper":"ويسبر","my":"ماي","fellow":"فيلو","americans":"أمريكانز","your":"يور","country":"كانتري","u064b":"يو صفر ستة أربعة بي","u0652":"يو صفر ستة خمسة اتنين","u0640":"يو صفر ستة أربعة صفر","whisper_c6l39.py":"ويسبر سي فايف إل ثري فور دوت بي واي","genai-c6l39-run-commands.txt":"جين إيه آي سي فايف إل ثري فور ران كوماندز دوت تي إكس تي","openai-whisper":"أوبن إيه آي ويسبر","gTTS":"جي تي تي إس","openai/whisper":"أوبن إيه آي سلاش ويسبر"})
SYM.update({"^":"كاريت"})
PROSE=PROSE+["genai-c6l39-audio-provenance.txt","whisper_c6l39.py","genai-c6l39-run-commands.txt","openai-whisper","openai/whisper"]
TABLE.update({"smoke/jfk.flac":"سموك سلاش جي إف كيه دوت فلاك","smoke/ar.wav":"سموك سلاش إيه آر دوت واف"})
FNS=FNS+["openai-whisper","smoke/jfk.flac","smoke/ar.wav","REF_AR"]
TABLE.update({"&":"أند","risk-log-template.md":"ريسك لوج تمبليت دوت إم دي","genai.owasp.org":"جين إيه آي دوت أواسب دوت أورج"})
TABLE.update({"design-doc-template.md":"ديزاين دوك تمبليت دوت إم دي","industrialempathy.com":"إندستريال إمباثي دوت كوم","cognitect.com":"كوجنيتكت دوت كوم","ADR":"إيه دي آر","genai-c6l39-weak-doc.md":"جين إيه آي سي سيكس إل ثري سيفن ويك دوك دوت إم دي","genai-c6l39-example-design-doc.md":"جين إيه آي سي سيكس إل ثري سيفن إجزامبل ديزاين دوك دوت إم دي"})
TABLE.update({"genai-c6l39-weak-vs-good.md": "جين إيه آي سي سيكس إل ثري سيفن ويك فيرسس جود دوت إم دي", "genai-c6l39-review-round.md": "جين إيه آي سي سيكس إل ثري سيفن ريفيو راوند دوت إم دي", "genai-c6l39-adr-1.md": "جين إيه آي سي سيكس إل ثري سيفن إيه دي آر وان دوت إم دي", "genai-c6l39-adr-2.md": "جين إيه آي سي سيكس إل ثري سيفن إيه دي آر تو دوت إم دي", "genai-c6l39-adr-1-superseded.md": "جين إيه آي سي سيكس إل ثري سيفن إيه دي آر وان سوبرسيدد دوت إم دي"})
TABLE.update({"genai-c6l39-example-doc-2.md": "جين إيه آي سي سيكس إل ثري سيفن إجزامبل دوك تو دوت إم دي", "genai-c6l39-review-round-2.md": "جين إيه آي سي سيكس إل ثري سيفن ريفيو راوند تو دوت إم دي", "genai-c6l39-genai-sections.md": "جين إيه آي سي سيكس إل ثري سيفن جين إيه آي سيكشنز دوت إم دي", "genai-c6l39-hard-exercise-solution.md": "جين إيه آي سي سيكس إل ثري سيفن هارد إكسرسايز سوليوشن دوت إم دي", "genai-c6l39-hard-exercise.md": "جين إيه آي سي سيكس إل ثري سيفن هارد إكسرسايز دوت إم دي", "0000-template.md": "زيرو زيرو زيرو زيرو داش تمبليت دوت إم دي", "peps.python.org": "بيبس دوت بايثون دوت أورج", "kubernetes/enhancements": "كوبرنيتيز سلاش إنهانسمنتس", "rust-lang": "راست لانج", "RFC": "آر إف سي", "PEP": "بي إي بي", "KEP": "كي إي بي"})
PROSE=PROSE+list(['genai-c6l39-example-doc-2.md', 'genai-c6l39-review-round-2.md', 'genai-c6l39-genai-sections.md', 'genai-c6l39-hard-exercise-solution.md', 'genai-c6l39-hard-exercise.md', '0000-template.md', 'peps.python.org', 'kubernetes/enhancements', 'rust-lang', 'RFC', 'PEP', 'KEP'])
TABLE.update({"genai-c6l39-adr-3.md": "جين إيه آي سي سيكس إل ثري سيفن إيه دي آر ثري دوت إم دي", "genai-c6l39-adr-4.md": "جين إيه آي سي سيكس إل ثري سيفن إيه دي آر فور دوت إم دي"})
PROSE=PROSE+list(['genai-c6l39-adr-3.md', 'genai-c6l39-adr-4.md'])
PROSE=PROSE+["genai-c6l39-weak-vs-good.md","genai-c6l39-review-round.md","genai-c6l39-adr-1-superseded.md","genai-c6l39-adr-1.md","genai-c6l39-adr-2.md","genai-c6l39-weak-doc.md","genai-c6l39-example-design-doc.md","design-doc-template.md","industrialempathy.com","cognitect.com","ADR"]
TABLE.update({"#":"هاش"})
PROSE=PROSE+["risk-log-template.md","genai.owasp.org"]
TABLE.update({"%":"في المية","aws.amazon.com":"إيه دبليو إس دوت أمازون دوت كوم"})
TABLE.update({"AWS":"إيه دبليو إس","GenAI":"جين إيه آي"})
PROSE=PROSE+["aws.amazon.com","AWS","GenAI"]
STAY="RAG, OWASP, LLM09, arXiv, NO ANSWER, embeddings, token, checkpointer-free English words, A/B/C in prose, Claude, Misinformation, Reduce hallucinations, Kelpie Bakery and other invented names inside quoted text"
TABLE.update({"cl100k":"سي إل مية كيه","o200k":"أو اتنين مية كيه"}); PROSE=PROSE+["cl100k","o200k"]
TABLE.update({"abstain_c4l1.py":"أبستين سي فور إل وان دوت بي واي"}); TABLE.update({"P"+str(i):"بي "+["","وان","تو","ثري","فور","فايف","سيكس"][i] for i in range(1,7)}); PROSE=PROSE+["abstain_c4l1.py"]+["P"+str(i) for i in range(1,7)]
USED={}
MISSING=set()
exec(open('/downloads/c4l3-rows.py',encoding='utf8').read()) if os.path.exists('/downloads/c4l3-rows.py') else None

# --- L39 rows
_P="جين إيه آي سي سيكس إل ثري ناين"
_D={'0':'زيرو','1':'وان','2':'تو','3':'ثري','4':'فور','5':'فايف','6':'سيكس','7':'سيفن','8':'إيت','9':'ناين'}
_L39={"genai-c6l39-pipeline.py":_P+" بايبلاين دوت بي واي","genai-c6l39-eval.py":_P+" إيفال دوت بي واي","genai-c6l39-golden.json":_P+" جولدن دوت جيسون","genai-c6l39-ci.yml":_P+" سي آي دوت واي إم إل",
"genai-c6l39-run-commands.txt":_P+" ران كوماندز دوت تي إكس تي","genai-c6l39-run1.log":_P+" ران وان دوت لوج","genai-c6l39-t0.5-run1.log":_P+" تي زيرو دوت فايف ران وان دوت لوج",
"eval_c6l39.py":"إيفال سي سيكس إل ثري ناين دوت بي واي","pipeline.py":"بايبلاين دوت بي واي","eval.py":"إيفال دوت بي واي","eval-report.log":"إيفال ريبورت دوت لوج",
"a01":"إيه زيرو وان","a04":"إيه زيرو فور","a05":"إيه زيرو فايف","u01":"يو زيرو وان","u02":"يو زيرو تو","u05":"يو زيرو فايف","t01":"تي زيرو وان",
"leave-policy.txt":"ليف بوليسي دوت تي إكس تي","expenses.txt":"إكسبينسيز دوت تي إكس تي","it-guide.txt":"آي تي جايد دوت تي إكس تي","office.txt":"أوفيس دوت تي إكس تي",
"eval-gate":"إيفال جيت","ubuntu-latest":"أوبونتو ليتست","EVAL_THRESHOLD":"إيفال ثريشهولد","GATES":"جيتس","golden set":"جولدن سيت","Wi-Fi":"واي فاي","IT-7":"آي تي داش سيفن","TF-IDF":"تي إف آي دي إف","no-answer":"نو آنسر","sys.exit":"سيس دوت إكزيت","sys":"سيس","exit":"إكزيت","answer_content":"آنسر كونتنت","answer_file":"آنسر فايل","abstain":"أبستين","tally":"تالي","tool":"تول","failed":"فيلد","status":"ستاتس","rate":"ريت","json":"جيسون","dumps":"دامبس","loads":"لودز","platform":"بلاتفورم","python_version":"بايثون فيرجن","version":"فيرجن","load":"لود","cases":"كيسيز","build":"بيلد","llm":"إل إل إم","lower":"لاور","all":"أول","any":"إني","kind":"كايند","reply":"ريبلاي","must":"ماست","must_not":"ماست نوت","k":"كي","v":"في","r":"آر","c":"سي","P":"بي","out":"أوت","log":"لوج","s":"إس","sc":"إس سي","res":"ريز","argv":"آر جي في","write":"رايت","print":"برنت","tolist":"تو ليست","utf8":"يو تي إف إيت","Capstone 3":"كابستون ثري","Capstone 2":"كابستون تو","L2-normalized":"إل تو نورمالايزد","SmolLM2":"سمول إل إل إم تو","stays are":"ستيز آر"}
for _h in []: pass
TABLE.update({"NO_ANSWER":"نو آنسر","THRESHOLD":"ثريشهولد","case":"كيس","check":"تشيك","encoding":"إنكودينج","file":"فايل","gates":"جيتس","learn":"ليرن","scikit":"ساي كيت","llama_cpp_python":"لاما سي بي بي بايثون","main":"مين","open":"أوبن","route":"روت","run_pipeline":"ران بايبلاين","score":"سكور","search":"سيرش"})
_X={"smoke/c6l39/golden.json":"سموك سلاش سي سيكس إل ثري ناين سلاش جولدن دوت جيسون","smoke/c6l38_docs":"سموك سلاش سي سيكس إل ثري إيت أندرسكور دوكس","models/":"موديلز سلاش","a06":"إيه زيرو سيكس","GitHub Actions":"جيت هاب أكشنز","GitHub":"جيت هاب"}
TABLE.update(_X); PROSE=PROSE+list(_X.keys())
TABLE.update(_L39); PROSE=PROSE+[k for k in _L39 if k not in ("k","v","r","c","P","s","sc","out","log","tool","all","any","sys","exit","load","version","build","cases","kind","reply","must","status","rate","tally","failed","res","write","print","llm","lower","json","dumps","loads","platform","python_version","argv","tolist","stays are","Wi-Fi","golden set","abstain","answer_content","answer_file","must_not","utf8","L2-normalized","sys.exit","eval-gate","ubuntu-latest","GATES","EVAL_THRESHOLD")]

FNS=FNS+["smoke/c6l39/golden.json"]
TABLE.update({"smoke/c6l39/golden.json":"سموك سلاش سي سيكس إل ثري ناين سلاش جولدن دوت جيسون","v4":"في فور","v5":"في فايف"})

# --- L40 rows
_Q="جين إيه آي سي سيكس إل فور زيرو"
_L40={"genai-c6l41-card.md":_Q+" كارد دوت إم دي","genai-c6l41-review.md":_Q+" ريفيو دوت إم دي","genai-c6l41-probe.py":_Q+" بروب دوت بي واي","genai-c6l41-run-commands.txt":_Q+" ران كوماندز دوت تي إكس تي",
"genai-c6l38-capstone1.py":"جين إيه آي سي سيكس إل ثري إيت كابستون وان دوت بي واي","genai-c6l38-why.py":"جين إيه آي سي سيكس إل ثري إيت واي دوت بي واي"}
TABLE.update(_L40); PROSE=PROSE+list(_L40.keys())
TABLE.update({"SYS":"إس واي إس","Search":"سيرش","Stub":"ستاب","Z":"زد","answer":"آنسر","choice":"تشويس","crlf":"سي آر إل إف","expenses":"إكسبينسيز","group":"جروب","ingest":"إنجست","kw":"كيه دبليو","lf":"إل إف","lookup_form":"لوك أب فورم","n_lf":"إن إل إف","passage":"باسيج","row":"رو","txt":"تي إكس تي"})
TABLE.update({"a02":"إيه زيرو تو","a08":"إيه زيرو إيت","L38":"إل تمانية وتلاتين","SmolLM2":"سمول إل إم اتنين","smoke/c6l38_docs":"سموك سلاش سي سيكس إل ثري إيت أندرسكور دوكس","smoke/c6l41/docs_crlf":"سموك سلاش سي سيكس إل فور زيرو سلاش دوكس أندرسكور سي آر إل إف"})
_L39.update({'a02':1,'a08':1,'L38':1})
FNS=FNS+["smoke/c6l41/docs_crlf","smoke/c6l38_docs","SmolLM2"]
_HX={'a':'إيه','b':'بي','c':'سي','d':'دي','e':'إي','f':'إف'}
def hexspell(t): return " ".join(U[int(c)] if c.isdigit() else _HX[c] for c in t)

_R="جين إيه آي سي سيكس إل فور وان"
_L41={"genai-c6l41-service.py":_R+" سيرفيس دوت بي واي","genai-c6l41-client.py":_R+" كلاينت دوت بي واي","genai-c6l41-Dockerfile":_R+" دوكر فايل","genai-c6l41-requirements.txt":_R+" ريكوايرمنتس دوت تي إكس تي","genai-c6l41-env.example":_R+" إنف دوت إجزامبل","genai-c6l41-run-commands.txt":_R+" ران كوماندز دوت تي إكس تي","genai-c6l41-runbook.md":_R+" ران بوك دوت إم دي","genai-c6l40-review.md":"جين إيه آي سي سيكس إل فور زيرو ريفيو دوت إم دي","genai-c6l39-pipeline.py":"جين إيه آي سي سيكس إل ثري ناين بايبلاين دوت بي واي"}
TABLE.update(_L41); PROSE=PROSE+list(_L41.keys())
TABLE.update({'Ask': 'آسك', 'BASE': 'بيس', 'BaseModel': 'بيز موديل', 'DEVNULL': 'ديف نل', 'Exception': 'إكسيبشن', 'FastAPI': 'فاست إيه بي آي', 'Field': 'فيلد', 'HTMLResponse': 'إتش تي إم إل ريسبونس', 'MAX_Q': 'ماكس كيو', 'PORT': 'بورت', 'Popen': 'بوبن', 'WARNING': 'وورنينج', 'app': 'آب', 'body': 'بودي', 'break': 'بريك', 'except': 'إكسبت', 'executable': 'إكزيكيوتابل', 'fastapi': 'فاست إيه بي آي', 'form': 'فورم', 'headers': 'هيدرز', 'health': 'هيلث', 'httpx': 'إتش تي تي بي إكس', 'max_length': 'ماكس لينث', 'min_length': 'مين لينث', 'pipeline': 'بايبلاين', 'post': 'بوست', 'pydantic': 'بيدانتيك', 'responses': 'ريسبونسيز', 'shown': 'شاون', 'sleep': 'سليب', 'srv': 'إس آر في', 'status_code': 'ستاتس كود', 'stdout': 'ستاندرد أوت', 'str': 'ستر', 'subprocess': 'ساببروسيس', 'text': 'تكست', 'timeout': 'تايم أوت', 'title': 'تايتل', 'try': 'ترا', 'warning': 'وورنينج'})
_N={"genai-c6l41-client-env.py":_R+" كلاينت إنف دوت بي واي","genai-c6l41-env-run1.log":_R+" إنف ران وان دوت لوج","genai-c6l41-env-run2.log":_R+" إنف ران تو دوت لوج","genai-c6l41-env-run1.stderr.log":_R+" إنف ران وان دوت ستاندرد إيرور دوت لوج","genai-c6l41-env-run2.stderr.log":_R+" إنف ران تو دوت ستاندرد إيرور دوت لوج"}
_N["md5"]="إم دي خمسة"
TABLE.update(_N); PROSE=PROSE+list(_N.keys())
_Z="جين إيه آي سي سيفن إل فور تو"
_C7={"genai-c7l43-keywords.py":_Z+" كيوردز دوت بي واي","genai-c7l43-keywords-run1.log":_Z+" كيوردز ران وان دوت لوج","genai-c7l43-keywords-run2.log":_Z+" كيوردز ران تو دوت لوج","genai-c7l43-keywords-run1.stderr.log":_Z+" كيوردز ران وان ستاندرد إيرور دوت لوج","genai-c7l43-keywords-run2.stderr.log":_Z+" كيوردز ران تو ستاندرد إيرور دوت لوج"}
for _i in "1234": _C7["genai-c7l43-fetch"+_i]=_Z+" فيتش "+{"1":"وان","2":"تو","3":"ثري","4":"فور"}[_i]
for _i in "123": _C7["genai-c7l43-ad"+_i]=_Z+" إيه دي "+{"1":"وان","2":"تو","3":"ثري"}[_i]
_C7["ad1"]="إيه دي وان";_C7["ad2"]="إيه دي تو";_C7["ad3"]="إيه دي ثري"
_C7["genai-c6l39-ci.yml"]="جين إيه آي سي سيكس إل ثري ناين سي آي دوت واي إم إل"
_C7["genai-c6l41-run-commands.txt"]=_R+" ران كوماندز دوت تي إكس تي"
_C7["genai-c6l41-run1.log"]=_R+" ران وان دوت لوج"
TABLE.update(_C7); PROSE=PROSE+list(_C7.keys())

# --- L42 Latin prose terms
_LAT={'LLMs': 'إل إل إم زد', 'AI': 'إيه آي', 'API': 'إيه بي آي', 'APIs': 'إيه بي آيز', 'FastAPI': 'فاست إيه بي آي', 'CV': 'سي في', 'README.md': 'ريد مي دوت إم دي', 'README': 'ريد مي', 'Dockerfile': 'دوكر فايل', 'Docker': 'دوكر', 'GitHub': 'جيت هب', 'LinkedIn': 'لينكد إن', 'Kubernetes': 'كوبرنيتس', 'Azure': 'أجور', 'React': 'رياكت', 'Terraform': 'تيرافورم', 'Prometheus': 'بروميثيوس', 'Grafana': 'جرافانا', 'GCP': 'جي سي بي', 'Python': 'بايثون', 'CI/CD': 'سي آي سي دي', 'CI': 'سي آي', 'MLOps': 'إم إل أوبس', 'NLP': 'إن إل بي', 'Qdrant': 'كيودرانت', 'Pinecone': 'باينكون', 'Etisalat': 'اتصالات', 'Pure Group': 'بيور جروب', 'ITGoals': 'آي تي جولز', 'Wuzzuf': 'وظّف', 'headline': 'هيدلاين', 'profile': 'بروفايل', 'pipelines': 'بايبلاينز', 'pipeline': 'بايبلاين', 'capstone': 'كابستون', 'commit': 'كوميت', 'eval': 'إيفال', 'junior': 'جونيور', 'mid': 'ميد', 'runbook': 'ران بوك', 'production': 'برودكشن', 'containeriz': 'كونتينرايز', 'evaluat': 'إيفاليوايت', 'fine-tun': 'فاين تيون', 'deploy': 'ديبلوي', 'monitor': 'مونيتر', 'LangChain': 'لانج تشين', 'Langchain': 'لانج تشين', 'HuggingFace': 'هاجنج فيس', 'Hugging Face': 'هاجنج فيس', 'OpenTelemetry': 'أوبن تيليمتري', 'DevOps': 'ديف أوبس', 'dataset': 'داتا سيت', 'datasets': 'داتا سيتس', 'Django': 'جانجو', 'Flask': 'فلاسك', 'MongoDB': 'مونجو دي بي', 'PostgreSQL': 'بوستجرس كيو إل', 'Redis': 'ريديس', 'Ollama': 'أولاما', 'vLLM': 'في إل إل إم', 'PyTorch': 'باي تورش', 'Transformers': 'ترانسفورمرز', 'SQL': 'إس كيو إل', 'TypeScript': 'تايب سكريبت', 'JavaScript': 'جافا سكريبت', 'Next.js': 'نكست جي إس', 'Node.js': 'نود جي إس', 'LlamaIndex': 'لاما إندكس', 'Sentry': 'سنتري', 'ELK': 'إي إل كيه', 'GPU': 'جي بي يو', 'SDK': 'إس دي كيه', 'REST': 'ريست', 'URL': 'يو آر إل', 'uvicorn': 'يوفيكورن', 'prompt': 'برومبت', 'cloud': 'كلاود', 'vector': 'فيكتور', 'Vector': 'فيكتور', 'chatbot': 'تشات بوت', 'chatbots': 'تشات بوتس', 'backend': 'باك إند', 'frontend': 'فرونت إند', 'embeddings': 'إمبيدينجز', 'quantization': 'كوانتيزيشن', 'octocat': 'أوكتوكات', 'scikit-learn': 'ساي كيت ليرن', 'client.py': 'كلاينت دوت بي واي', 'final.py': 'فاينال دوت بي واي', 'gists': 'جستس'}
TABLE.update(_LAT); PROSE=PROSE+list(_LAT.keys())

_L43={'masterprompting': 'ماستر برومبتنج', 'systemdesign.academy': 'سيستم ديزاين دوت أكاديمي', 'systemdesign': 'سيستم ديزاين', 'JSON': 'جيسون', 'POST': 'بوست', 'GET': 'جيت', 'STAR': 'ستار', 'senior': 'سينيور', 'staff': 'ستاف', 'pytest': 'باي تيست', 'FAISS': 'فايس', 'HNSW': 'إتش إن إس دبليو', 'pgvector': 'بي جي فيكتور', 'Postgres': 'بوستجرس', 'GraphQL': 'جراف كيو إل', 'LangSmith': 'لانج سميث', 'langgraph': 'لانج جراف', 'pydantic': 'بايدانتيك', 'RRF': 'آر آر إف', 'overfitting': 'أوفرفيتنج', 'fine-tune': 'فاين تيون', 'overlap': 'أوفرلاب', 'chunk': 'تشانك', 'chunks': 'تشانكس', 'reranker': 'ريرانكر', 'deployment': 'ديبلويمنت', 'containerization': 'كونتينرايزيشن', 'trace': 'تريس', 'traces': 'تريسز', 'callbacks': 'كول باكس', 'agent': 'إيجنت', 'agents': 'إيجنتس', 'evals': 'إيفالز', 'graph': 'جراف', 'golden': 'جولدن', 'harness': 'هارنس', 'schema': 'سكيما', 'Mock interview': 'موك إنترفيو', 'Generative AI': 'جنراتيف إيه آي'}
TABLE.update(_L43); PROSE=PROSE+list(_L43.keys())
exec(open('/downloads/c7l43-rows2.py',encoding='utf8').read())
def look(t,where=''):
    if re.fullmatch(r'\d+(\.\d+)*',t): v=numtok(t); USED[t]=v; return v
    if t in TABLE: USED[t]=TABLE[t]; return TABLE[t]
    return None
WORD=re.compile(r'[A-Za-z0-9_]+(?:\.[0-9]+)*|\*\*|\d+(?:\.\d+)+|==|\+=|[^\sA-Za-z0-9_]')

_O=["zero","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"]
_TY=["","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"]
def enw(n):
    if n<20: return _O[n]
    if n<100: return _TY[n//10]+("" if n%10==0 else " "+_O[n%10])
    if n<1000: return _O[n//100]+" hundred"+("" if n%100==0 else " "+enw(n%100))
    if n<1000000: return enw(n//1000)+" thousand"+("" if n%1000==0 else " "+enw(n%1000))
    return " ".join(_O[int(c)] for c in str(n))
def enyear(n):
    a,b=divmod(n,100)
    if 2000<=n<=2009: return "two thousand"+("" if b==0 else " "+enw(b))
    return enw(a)+" "+("oh "+_O[b] if 0<b<10 else ("hundred" if b==0 else enw(b)))
def ennum(text):
    text=re.sub(r'(?<![A-Za-z0-9.])(\d+)\.(\d+)(?![0-9A-Za-z])',lambda m:' '+enw(int(m.group(1)))+' point '+' '.join(_O[int(c)] for c in m.group(2))+' ',text)
    def tm(m):
        h,mi=int(m.group(1)),int(m.group(2)); return enw(h)+("" if mi==0 else (" oh "+_O[mi] if mi<10 else " "+enw(mi)))
    text=re.sub(r'(?<![A-Za-z0-9:])(\d{1,2}):(\d{2})(?![0-9])',tm,text)
    def one(m):
        t=m.group(0); r=t.replace(',','')
        if ',' not in t and len(r)==4 and r[:2] in ('19','20'): v=enyear(int(r))
        elif len(r)>6: v=" ".join(_O[int(c)] for c in r)
        else: v=enw(int(r))
        return ' '+v+' '
    return re.sub(r'(?<![A-Za-z0-9])\d+(?:,\d{3})*(?![0-9A-Za-z])',one,text)

def english(text,dash=False):
    # quoted English text: unchanged, digits -> words, a literal backslash-n -> spoken
    for fn in FNS: text=text.replace(fn,' '+look(fn)+' ')
    text=text.replace('L2-normalized',' '+look('L2-normalized')+' ')
    text=re.sub(r'(?<![A-Za-z0-9_])utf8(?![A-Za-z0-9_])',lambda m:look('utf8'),text)
    text=text.replace('http://',' إتش تي تي بي كولون سلاش سلاش ')
    text=text.replace('127.0.0.1:',' واحد اتنين سبعة دوت صفر دوت صفر دوت واحد كولون ')
    text=re.sub(r'(?<![A-Za-z0-9])-m(?![A-Za-z0-9])',' داش إم ',text)
    text=text.replace('->',' '+SYM['->']+' ')
    text=text.replace('--',' داش داش ').replace(' -m',' داش إم')
    text=re.sub(r'(?<=[A-Za-z0-9]):(?=[A-Za-z/])',' كولون ',text)
    text=text.replace('/',' slash ').replace('=',' '+SYM['=']+' ').replace('(',' open paren ').replace(')',' close paren ')
    text=text.replace('&',' '+look('&')+' ')
    text=text.replace('#',' '+look('#')+' ')
    text=text.replace('%',' percent ').replace('×',' times ').replace('\$',' dollar ')
    text=text.replace('\\n',' '+look('\\n')+' ')
    text=re.sub(r'\bP(\d)\b',lambda m:'P '+_O[int(m.group(1))],text)
    text=ennum(text)
    text=text.replace('GPT-','GPT ')
    text=re.sub(r'(?<=[A-Za-z ])-(?=[A-Za-z])',' ',text)

    text=text.replace('|',' '+SYM['|']+' ')
    if dash: text=re.sub(r'(?<=[a-z]{3})-(?=[a-z]{3})',' ',text)
    if dash: text=re.sub(r'(?<=[A-Za-z0-9])-(?=[A-Za-z0-9])',' '+SYM['-']+' ',text)
    for k in ('q_proj','v_proj'): text=re.sub(r'(?<![A-Za-z0-9_])'+k+r'(?![A-Za-z0-9_])',lambda m:look(k),text)
    return text
def digrun(t):
    # numbers rule: runs of 3+ digits are read digit by digit; 1-2 digit numbers stay numbers (Arabic-Indic digits too)
    t=''.join(str(int(c)) for c in t)
    v=(" ".join(U[int(d)] for d in t) if len(t)>=3 else look(t)); USED[t]=v; return v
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
                elif part in ('none','root','ok'): out.append(part)
                elif part and ' ' not in s and (out and out[-2:-1]==[TABLE['r']]): out.append(code_line(part))
                elif part and ' ' not in s: out.append(english(part,dash=True))
                elif part: out.append(english(part,dash=True))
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
LOGSTAY={'items','step','parent','root','error','ok','ms'}
def log_line(line):
    line=line.replace('SmolLM2-135M-Instruct-Q8_0',' '+TABLE['SmolLM2-135M-Instruct']+' داش '+TABLE['Q8_0']+' ').replace('[L]',' '+SYM['[']+' '+TABLE['L']+' '+SYM[']']+' ')
    for _k in ('before-after-report-c4l3.txt','c4l3','llama_cpp','30m','12h'): line=re.sub(r'(?<![A-Za-z0-9_])'+re.escape(_k)+r'(?![A-Za-z0-9_])',lambda m:' '+look(_k)+' ',line)
    for k in sorted(['v4','v5']+[x for x in _L39 if '.' in x or x in ('a01','a02','a04','a05','a08','u01','u02','u05','t01','v4','v5','L38')],key=len,reverse=True):
        line=re.sub(r'(?<![A-Za-z0-9_])'+re.escape(k)+r'(?![A-Za-z0-9_])',lambda m:' '+look(k)+' ',line)
    line=line.replace('#',' '+look('#')+' ')
    for fn in FNS: line=line.replace(fn,' '+look(fn)+' ')
    m=re.match(r'^CONV (\d+) \| (.*)$',line)
    if m: return look("CONV")+" "+look(m.group(1))+" "+SYM['|']+" "+english(m.group(2))
    m=re.match(r'^  (history): (.*?) / (.*)$',line)
    if m: return "  "+m.group(1)+" "+SYM[':']+" "+english(m.group(2))+" "+S2('/')+" "+english(m.group(3))
    m=re.match(r'^  (.*?): (.*) -> (none|P\d) (HIT|MISS)$',line)
    if m: return "  "+label(m.group(1))+" "+SYM[':']+" "+english(m.group(2))+" "+S2('->')+" "+(look(m.group(3)) if m.group(3)!='none' else 'none')+" "+look(m.group(4))
    m=re.match(r'^(.*): retrieval hit (\d+) of (\d+)$',line)
    if m: return label(m.group(1))+' '+SYM[':']+' retrieval hit '+look(m.group(2))+' of '+look(m.group(3))
    m=re.match(r'^(?:SET) (.*)$',line)
    if m: return "SET "+english(m.group(1))
    m=re.match(r'^QUESTION (\d+) \| (.*)$',line)
    if m: return "QUESTION "+look(m.group(1))+" "+SYM['|']+" "+english(m.group(2))
    m=re.match(r'^  (answer): (.*)$',line)
    if m: return "  answer "+SYM[':']+" "+english(m.group(2))
    m=re.match(r'^  (raised): (\w+): (.*)$',line)
    if m: return "  raised "+SYM[':']+" "+look(m.group(2))+" "+SYM[':']+" "+english(m.group(3))
    out=[]
    prevar=False
    for t in re.findall(r"[\u0600-\u06FF]+|[A-Za-z0-9_]+(?:\.[0-9]+)+|[A-Za-z0-9_]+|->|==|::|[^\sA-Za-z0-9_\u0600-\u06FF]",line):
        if re.fullmatch(r'[\u0600-\u06FF]+',t): out.append(t); prevar=True; continue  # Arabic data stays as written
        if t=='.' and prevar: prevar=False; out[-1]+='.'; continue  # period right after a quoted Arabic word is silent
        prevar=False
        if re.fullmatch(r'\d+',t): out.append(digrun(t)); continue
        if re.fullmatch(r'\d+(\.\d+)+',t): out.append(look(t)); continue
        if t in SYM: out.append(SYM[t]); USED[t]=SYM[t]; continue
        if re.fullmatch(r'[0-9a-f]{8}',t) and re.search(r'\d',t) and re.search(r'[a-f]',t): out.append(hexspell(t)); continue
        out.append(t)  # label words and ordinary English words stay English
    return " ".join(out)
def label(s):
    return " ".join(SYM[w] if w in SYM else w for w in re.findall(r"[A-Za-z]+|[^\sA-Za-z]",s) ) if False else re.sub(r"\[L\]",SYM['[']+" "+look('L')+" "+SYM[']'],s).replace(' + ',' '+SYM['+']+' ')


def log_en(line):
    # logs are voiced under the English rule: numbers and symbols are English words, no Arabic word
    x=line
    x=x.replace('python 3.12.16','python three point twelve point sixteen').replace('llama_cpp 0.3.38','llama cpp zero point three point thirty eight')
    x=x.replace('SmolLM2-135M-Instruct-Q8_0','SmolLM two one thirty five M Instruct Q eight zero')
    x=x.replace('SmolLM2','SmolLM two').replace('before-after-report-c4l3.txt','before after report c four l three dot txt')
    x=re.sub(r'\bc4l3\b','c four l three',x)
    x=x.replace('[L]','L').replace('|',' pipe ').replace('=',' equals ').replace('$',' dollar ').replace('(',' open paren ').replace(')',' close paren ').replace('/',' slash ')
    x=x.replace('_',' ').replace(' + ',' plus ')
    x=re.sub(r'(?<=\d):(?=\s|$)',' colon ',x); x=x.replace(':',' colon ')
    x=re.sub(r'(?<=\w)\+(?=\w)',' plus ',x); x=re.sub(r'(?<![\w])\+(?=\d)',' plus ',x)
    x=re.sub(r'(?<![\w])-(?=\d)',' minus ',x)
    x=re.sub(r'(?<=[A-Za-z0-9]) ?-(?= ?[A-Za-z])',' ',x)
    x=re.sub(r'\b(\d+)m\b',lambda m:enw(int(m.group(1)))+' m',x); x=re.sub(r'\b(\d+)h\b',lambda m:enw(int(m.group(1)))+' h',x)
    x=ennum(x)
    return re.sub(r'\s+',' ',x).strip()
def apply(text):
    segs=re.split(r'(```[a-z]*\n.*?\n```)',text,flags=re.S); res=[]
    for sg in segs:
        if sg.startswith('```'):
            lang=sg.split('\n')[0][3:]; lines=sg.split('\n'); body=lines[1:-1]
            fn=(lambda l: english(l)) if lang=='quote' else (code_line if lang in ('python','yaml') else log_en)
            res.append("\n".join([lines[0]]+[fn(l) for l in body]+[lines[-1]]))
        else:
            for k in sorted(PROSE,key=len,reverse=True):
                prose_k=k
                sg=re.sub(r'(?<![A-Za-z0-9_])'+re.escape(k)+r'(?![A-Za-z0-9_])',lambda m:look(k),sg)
            res.append(sg)
    return "".join(res)
if __name__=="__main__":
    os.makedirs('/downloads/genai-c4l3-v1finalspoken',exist_ok=True)
    for f in sorted(glob.glob('/downloads/genai-c4l3-v1final/*.txt')):
        t=open(f,encoding='utf8').read()
        open('/downloads/genai-c4l3-v1finalspoken/'+os.path.basename(f).replace("final","spoken"),'w',encoding='utf8').write(apply(t))
    rows=sorted(USED.items(),key=lambda x:(-len(x[0]),x[0]))
    open('/downloads/genai-c4l3-pronunciation-table.tsv','w',encoding='utf8').write("key\tvalue\n"+"\n".join(f"{k}\t{v}" for k,v in rows)+"\n")
    print('rows',len(rows),'MISSING',sorted(MISSING))
