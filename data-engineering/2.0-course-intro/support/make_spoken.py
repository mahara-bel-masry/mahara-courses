#!/usr/bin/env python3
# DE Course 2 intro v2: spoken layer = written layer with every Latin token replaced by TABLE (mechanical).
import re,sys
TABLE={'Python':'بايثون','Data':'داتا','Engineer':'إنجينير','Engineering':'إنجينيرينج','venv':'في إن في',
'pip':'بيب','uv':'يو في','script':'سكريبت','str':'إس تي آر','methods':'ميثودز','split':'سبليت','strip':'ستريب',
'replace':'ريبليس','f-strings':'إف سترينجز','lists':'ليستس','dicts':'ديكتس','sets':'سيتس','tuples':'تابلز',
'functions':'فانكشنز','modules':'موديولز','CSV':'سي إس في','JSON':'جيسون','Excel':'إكسل','Parquet':'باركيه',
'parsing':'بارسينج','time':'تايم','zones':'زونز','classes':'كلاسز','dataclasses':'داتا كلاسز','typing':'تايبينج',
'pipelines':'بايب لاينز','generators':'جنريترز','iterators':'إيتريترز','context':'كونتكست','managers':'مانجرز',
'REST':'ريست','API':'إيه بي آي','APIs':'إيه بي آيز','requests':'ريكوستس','pagination':'باجينيشن','retries':'ريتريز',
'timeouts':'تايم أوتس','pandas':'باندا','merges':'ميرجز','merge':'ميرج','groupby':'جروب باي','pivot':'بيفوت','melt':'ميلت',
'dtypes':'دي تايبس','logging':'لوجينج','pytest':'باي تيست','ETL':'إي تي إل','run':'ران','R':'آر','GitHub':'جيت هاب','README':'ريدمي'}
t=open('de-c2-intro-script-v2-written.txt').read()
out=[]
for line in t.split('\n'):
    if line.startswith('## '): out.append(line); continue
    out.append(re.sub(r'[A-Za-z][A-Za-z\-]*',lambda m:TABLE[m.group(0)],line))
s='\n'.join(out)
open('de-c2-intro-script-v2-spoken.txt','w').write(s)
body=re.sub(r'^## .*$','',s,flags=re.M)
left=re.findall(r'[A-Za-z0-9]',body)
print('latin/digits left in spoken:',len(left))
