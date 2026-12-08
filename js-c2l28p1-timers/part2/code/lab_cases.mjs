const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
function line(name, value) {
  console.log('stage ' + name + ':', value);
}
const zero = await new Promise((resolve) => {
  const start = performance.now();
  setTimeout(() => resolve(Math.round(performance.now() - start)), 0);
});
line('zero delay ms', zero);
const loaded = await new Promise((resolve) => {
  const start = performance.now();
  setTimeout(() => resolve(Math.round(performance.now() - start)), 5);
  const blockStart = performance.now();
  while (performance.now() - blockStart < 30) {}
});
line('loaded delay ms', loaded);
let ticks = 0;
await new Promise((resolve) => {
  const id = setInterval(() => {
    ticks += 1;
    if (ticks === 3) {
      clearInterval(id);
      resolve();
    }
  }, 5);
});
line('interval ticks', ticks);
let fired = false;
const cleared = setTimeout(() => {
  fired = true;
}, 5);
clearTimeout(cleared);
await wait(15);
line('cleared timer fired', fired);
const unrefId = setTimeout(() => {}, 100);
unrefId.unref();
line('unref has ref', unrefId.hasRef());
const args = await new Promise((resolve) => setTimeout((a, b) => resolve(a + ' ' + b), 0, 'first', 'second'));
line('args passed', args);
const selfName = await new Promise((resolve) => setTimeout(function () { resolve(this.constructor.name); }, 0));
line('this name', selfName);
const order = await new Promise((resolve) => {
  const seen = [];
  setTimeout(() => seen.push('a'), 5);
  setTimeout(() => seen.push('b'), 5);
  setTimeout(() => resolve(seen.join('')), 25);
});
line('same delay order', order);
line('cases run', 9);
