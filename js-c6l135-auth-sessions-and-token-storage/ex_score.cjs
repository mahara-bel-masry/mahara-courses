const r=require('./score.cjs')();
for(const k of ['models','criteria','cells','pass','fail','winner']) console.log(k+'='+r[k]);
