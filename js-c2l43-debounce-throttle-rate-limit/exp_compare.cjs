const times = [0, 10, 20, 30, 100];
const wait = 30;
const debounceFires = times.length ? 1 : 0;
let last = null;
let throttleFires = 0;
for (const t of times) { if (last === null || t - last >= wait) { last = t; throttleFires += 1; } }
const fired = [];
for (const t of times) { const live = fired.filter((x) => x > t - 200); if (live.length < 2) fired.push(t); }
console.log('raw', times.length);
console.log('debounce', debounceFires);
console.log('throttle', throttleFires);
console.log('ratelimit', fired.length);
