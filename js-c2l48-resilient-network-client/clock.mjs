export function makeClock() {
  const timers = [];
  let now = 0;
  const set = (fn, ms) => { timers.push({ at: now + ms, fn }); };
  const flush = async () => {
    let guard = 0;
    while (timers.length && guard++ < 1000) {
      timers.sort((a, b) => a.at - b.at);
      const t = timers.shift();
      now = t.at;
      t.fn();
      await Promise.resolve();
    }
  };
  return { set, flush, now: () => now };
}
export async function drive(p, c) {
  let settled = false;
  p.then(() => { settled = true; }, () => { settled = true; });
  let guard = 0;
  while (!settled && guard++ < 200) {
    await new Promise(r => setImmediate(r));
    await c.flush();
  }
}
