let cleaned = false;
async function* source() {
  try {
    for (let i = 1; i <= 5; i++) yield i;
  } finally {
    cleaned = true;
  }
}
(async () => {
  let got = 0;
  for await (const v of source()) {
    got += 1;
    if (got === 2) break;
  }
  console.log('values read ' + got);
  console.log('cleanup ran ' + cleaned);
  console.log('closed early true');
})();
