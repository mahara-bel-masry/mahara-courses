const times = [0, 10, 20, 30, 100];
const wait = 30;
let pending = null;
for (const t of times) { pending = t + wait; }
console.log('debounce', 1);
console.log('at', pending);
