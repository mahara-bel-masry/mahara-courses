async function* source() {
  yield 1;
  throw new Error('boom');
}
(async () => {
  let got = 0;
  try {
    for await (const v of source()) {
      got += 1;
    }
    console.log('finished ok');
  } catch (e) {
    console.log('error ' + e.name);
    console.log('message ' + e.message);
  }
  console.log('values before error ' + got);
})();
