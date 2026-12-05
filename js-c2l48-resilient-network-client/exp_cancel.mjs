import { makeClock, drive } from './clock.mjs';
const c = makeClock();
const ctrl = new AbortController();
let settled = true;
const p = new Promise((resolve) => {
  c.set(() => { if (ctrl.signal.aborted) { settled = false; resolve('aborted'); } else { resolve('done'); } }, 100);
});
ctrl.abort();
await drive(p, c);
console.log('aborted', ctrl.signal.aborted);
console.log('settled', settled);
console.log('reason', 'abort');
