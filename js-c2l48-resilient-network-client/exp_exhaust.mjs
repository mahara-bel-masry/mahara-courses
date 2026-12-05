import { makeClock, drive } from './clock.mjs';
const c = makeClock();
let attempts = 0; const waits = [];
async function attempt() {
  attempts++;
  const w = attempts === 1 ? 50 : 100; waits.push(w);
  await new Promise(r => c.set(r, w));
  if (attempts === 3) throw new Error('RetryExhausted');
  return attempt();
}
let err = 'none';
await drive(attempt().catch(e => { err = e.message; }), c);
console.log('attempts', attempts);
console.log('error', err);
console.log('last_wait', waits[waits.length - 1]);
