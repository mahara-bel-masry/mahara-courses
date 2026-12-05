let ticks = 0;
const t0 = Date.now();
const id = setInterval(() => { ticks += 1; }, 10);
setTimeout(() => {
  clearInterval(id);
  console.log('ticks', ticks);
  console.log('elapsed', Date.now() - t0);
}, 120);
