import { makeClock, drive } from './clock.mjs';
const c = makeClock();
const start = Date.now();
let attempts = 0;
async function attempt() {
  attempts++;
  if (attempts < 3) { const w = attempts === 1 ? 50 : 100; await new Promise(r => c.set(r, w)); return attempt(); }
  return 'ok';
}
await drive(attempt(), c);
const real = Date.now() - start;
console.log('virtual_total', c.now());
console.log('real_elapsed_is_zero', real < 5);
