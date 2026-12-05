async function run() {
  console.log('await one');
  await null;
  console.log('await two');
}
console.log('sync start');
run();
console.log('sync end');
