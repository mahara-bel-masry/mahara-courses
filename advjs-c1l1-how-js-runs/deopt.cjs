function sumAll(values) {
  let total = 0;
  for (const v of values) total += v;
  return total;
}

const numbers = Array.from({ length: 200000 }, (_, i) => i % 97);

console.time("numbers only");
for (let r = 0; r < 40; r++) sumAll(numbers);
console.timeEnd("numbers only");

const mixed = numbers.slice();
mixed[100000] = "oops";

console.time("one string inside");
for (let r = 0; r < 40; r++) sumAll(mixed);
console.timeEnd("one string inside");

console.log(typeof sumAll(numbers), typeof sumAll(mixed));
