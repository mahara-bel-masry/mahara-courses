async function run() {
  for (const id of [1, 2, 3]) {
    console.log('seq start', id);
    await null;
    console.log('seq end', id);
  }
}
run();
console.log('after call');
