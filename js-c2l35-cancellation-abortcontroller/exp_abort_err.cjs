function task(signal) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => resolve('done'), 200);
    signal.addEventListener('abort', () => {
      clearTimeout(t);
      const e = new Error('aborted');
      e.name = 'AbortError';
      reject(e);
    });
  });
}
const c = new AbortController();
const p = task(c.signal).then(() => console.log('resolved')).catch((e) => console.log('caught name:', e.name));
setTimeout(() => c.abort(), 50);
p.then(() => console.log('settled'));
