function job(name, signal) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => resolve(name), 120);
    signal.addEventListener('abort', () => {
      clearTimeout(t);
      const e = new Error('aborted');
      e.name = 'AbortError';
      reject(e);
    });
  });
}
const controllers = [0, 1, 2, 3, 4].map(() => new AbortController());
const jobs = controllers.map((c, i) => job('job' + i, c.signal).then(() => 'ok', (e) => e.name));
setTimeout(() => { controllers[1].abort(); controllers[3].abort(); }, 40);
Promise.all(jobs).then((r) => {
  console.log('results:', r.join(','));
  console.log('ok count:', r.filter((x) => x === 'ok').length);
  console.log('abort count:', r.filter((x) => x === 'AbortError').length);
});
