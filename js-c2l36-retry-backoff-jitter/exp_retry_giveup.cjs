let calls = 0;
const max = 3;
function alwaysFails() {
  calls += 1;
  console.log('attempt', calls, 'fail');
  return false;
}
for (let i = 1; i <= max; i += 1) {
  if (alwaysFails()) break;
  if (i === max) console.log('gave up after', max);
}
