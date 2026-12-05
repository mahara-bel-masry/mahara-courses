async function* infinite() {
  let i = 0;
  while (true) {
    i += 1;
    yield { page: i, items: 3 };
  }
}
(async () => {
  let count = 0, items = 0;
  for await (const p of infinite()) {
    count += 1;
    items += p.items;
    if (count === 3) break;
  }
  console.log('pages ' + count);
  console.log('items ' + items);
  console.log('stopped early true');
})();
