(async () => {
  const arr = [Promise.resolve(1), Promise.resolve(2), Promise.resolve(3)];
  let seen = 0;
  for await (const v of arr) {
    seen += 1;
  }
  console.log('values seen ' + seen);
  const obj = { async *[Symbol.asyncIterator]() { yield 7; yield 8; } };
  let sum = 0;
  for await (const v of obj) sum += v;
  console.log('sum ' + sum);
  console.log('async iterable true');
})();
