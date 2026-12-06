function withTimeout(ms) {
  const c = new AbortController();
  const t = setTimeout(() => c.abort('timeout'), ms);
  return { signal: c.signal, done: () => clearTimeout(t) };
}
const guard = withTimeout(60);
const work = new Promise((resolve) => setTimeout(() => resolve('finished'), 200));
work.then((v) => console.log('work value:', v));
guard.signal.addEventListener('abort', () => console.log('guard aborted:', String(guard.signal.reason)));
setTimeout(() => { guard.done(); console.log('guard cleared'); }, 150);
