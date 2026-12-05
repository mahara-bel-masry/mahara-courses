import { makeClock, drive } from './clock.mjs';
const c = makeClock();
const waits = [];
let attempts = 0;
async function attempt() {
  attempts++;
  if (attempts < 3) { const w = attempts === 1 ? 50 : 100; waits.push(w); await new Promise(r => c.set(r, w)); return attempt(); }
  return 'ok';
}
let result = 'none';
await drive(attempt().then(v => { result = v; }), c);
console.log('attempts', attempts);
console.log('waits', waits[0] + '>' + waits[1]);
console.log('result', result);
