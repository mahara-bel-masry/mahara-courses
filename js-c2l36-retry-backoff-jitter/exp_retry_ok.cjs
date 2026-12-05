let calls = 0;
function flaky() {
  calls += 1;
  const ok = calls >= 3;
  console.log('attempt', calls, ok ? 'ok' : 'fail');
  return ok;
}
let attempt = 0;
while (attempt < 5) {
  attempt += 1;
  if (flaky()) { console.log('done on attempt', attempt); break; }
}
