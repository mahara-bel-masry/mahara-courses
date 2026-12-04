let current = 'first';
const show = () => current;
current = 'second';
console.log(show());
function withValue(value) {
  return () => value;
}
const fixed = withValue(current);
current = 'third';
console.log(fixed(), show());
const timers = [];
for (var i = 0; i < 3; i++) timers.push(() => i);
console.log(timers.map((f) => f()));
