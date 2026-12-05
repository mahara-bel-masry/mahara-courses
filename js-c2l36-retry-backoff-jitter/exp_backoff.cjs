const base = 100;
const cap = 400;
let delay = base;
for (let i = 1; i <= 4; i += 1) {
  console.log('attempt', i, 'wait', delay);
  delay = Math.min(delay * 2, cap);
}
