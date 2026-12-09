const lh = require('./lh.cjs');
const before = lh.load('before.json');
const after = lh.load('after.json');
const pick = ['largest-contentful-paint', 'total-blocking-time', 'render-blocking-resources'];
console.log('before_performance=' + lh.scoreOf(before, 'performance'));
console.log('after_performance=' + lh.scoreOf(after, 'performance'));
console.log('delta_performance=' + (lh.scoreOf(after, 'performance') - lh.scoreOf(before, 'performance')));
pick.forEach((id) => {
  const b = lh.find(before, id).numericValue;
  const a = lh.find(after, id).numericValue;
  console.log(id + '_before=' + b);
  console.log(id + '_after=' + a);
});
console.log('savings_before_ms=' + lh.totalSavings(before));
console.log('savings_after_ms=' + lh.totalSavings(after));
console.log('failing_before=' + lh.failing(before).length);
console.log('failing_after=' + lh.failing(after).length);
