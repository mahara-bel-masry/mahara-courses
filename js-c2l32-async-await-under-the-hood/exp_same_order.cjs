console.log('start');
Promise.resolve()
  .then(() => console.log('chain step one'))
  .then(() => console.log('chain step two'));
(async () => {
  await null;
  console.log('await step one');
  await null;
  console.log('await step two');
})();
console.log('end');
