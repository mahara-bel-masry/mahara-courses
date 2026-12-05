const t0 = Date.now();
setTimeout(() => console.log('zero', Date.now() - t0), 0);
setTimeout(() => console.log('one', Date.now() - t0), 1);
setTimeout(() => console.log('four', Date.now() - t0), 4);
