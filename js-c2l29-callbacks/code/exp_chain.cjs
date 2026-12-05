let count = 0;
function next() {
  count += 1;
  console.log('step', count);
  if (count < 5) setTimeout(next, 0);
  else console.log('finished at', count);
}
setTimeout(next, 0);
