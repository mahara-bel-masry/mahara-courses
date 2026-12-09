module.exports = [
  ['averagePrice بيرجع رقمين بعد الفاصلة', m => m.averagePrice([{price:10},{price:20}]) === '15.00'],
  ['firstItem على ليستة فاضية بيرجع نص فاضي', m => m.firstItem([]) === null],
  ['isFree على نص صفر مش بتعتبره صفر', m => m.isFree({price:'0'}) === false],
  ['addItem مش بيعدل الليستة اللي جوه', m => { const a = []; m.addItem(a,{price:1}); return a.length === 0; }],
  ['loadConfig على نص غلط بيرجع نص فاضي', m => m.loadConfig('not json') === null],
  ['firstItem بيرجع اسم أول عنصر', m => m.firstItem([{name:'a'}]) === 'a'],
  ['isFree على صفر رقم بتعتبره صفر', m => m.isFree({price:0}) === true],
  ['loadConfig بيقرا الوقت من النص', m => m.loadConfig('{"timeout":5}') === 5],
  ['addItem بيرجع ليستة فيها العنصر الجديد', m => m.addItem([],{price:1}).length === 1],
  ['sumPrice بيجمع الأسعار', m => m.sumPrice([{price:10},{price:20},{price:30}]) === 60]
];
