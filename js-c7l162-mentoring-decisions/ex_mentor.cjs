const fs=require('fs');
const read=f=>fs.readFileSync(__dirname+'/'+f,'utf8').split('\n').filter(l=>l.trim());
const bullets=f=>read(f).filter(l=>l.trim().startsWith('- ')).length;
const steps=read('explain-plan.md').filter(l=>/^\d+\./.test(l.trim())).length;
const jargon=read('jargon-map.md').filter(l=>l.trim().startsWith('|')&&!l.includes('---')&&!l.includes('المصطلح')).length;
const jleft=read('jargon-map.md').filter(l=>l.includes('ناقصة')).length;
const questions=bullets('questions.md');
const answers=bullets('answers.md');
const costCols=read('cost-table.md').find(l=>l.trim().startsWith('|')).split('|').filter(x=>x.trim()).length-1;
const rewrites=fs.readdirSync(__dirname+'/drafts').filter(f=>f.endsWith('.md')).length;
const unc=read('unclear.md').filter(l=>l.trim().startsWith('|')&&!l.includes('---')&&!l.includes('النقطة'));
const before=unc.filter(l=>l.split('|')[2].trim()==='نعم').length;
const after=unc.filter(l=>l.split('|')[3].trim()==='نعم').length;
const out=[
'decisions='+bullets('session-notes.md'),
'steps='+steps,
'jargon='+jargon,
'jargon_left='+jleft,
'questions='+questions,
'ready_answers='+answers,
'cost_columns='+costCols,
'rewrites='+rewrites,
'unclear_before='+before,
'unclear_after='+after].join('\n');
console.log(out);
