const t0 = Date.now();
setTimeout(() => console.log('fired after', Date.now() - t0), 10);
const end = Date.now() + 80;
while (Date.now() < end) {}
console.log('blocked', Date.now() - t0);
