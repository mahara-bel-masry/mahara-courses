let writes = 0;
function sendOnce(failAfterWrite) {
  writes += 1;
  if (failAfterWrite) { console.log('attempt', writes, 'wrote then failed'); return false; }
  console.log('attempt', writes, 'wrote and confirmed');
  return true;
}
let attempt = 0;
while (attempt < 3) {
  attempt += 1;
  if (sendOnce(attempt === 1)) break;
}
console.log('total writes', writes);
