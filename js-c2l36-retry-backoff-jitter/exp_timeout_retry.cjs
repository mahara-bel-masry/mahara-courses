function attemptOnce(n, slow) {
  return new Promise((resolve, reject) => {
    const t = setTimeout(() => {
      if (slow) { const e = new Error('slow'); e.name = 'TimeoutError'; reject(e); }
      else resolve('ok');
    }, slow ? 80 : 20);
    setTimeout(() => { if (slow) { clearTimeout(t); const e = new Error('slow'); e.name = 'TimeoutError'; reject(e); } }, 40);
  });
}
(async () => {
  for (let i = 1; i <= 3; i += 1) {
    try {
      const v = await attemptOnce(i, i === 1);
      console.log('attempt', i, 'result', v);
      break;
    } catch (e) {
      console.log('attempt', i, 'error', e.name);
    }
  }
})();
