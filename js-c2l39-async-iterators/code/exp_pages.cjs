const pages = [3, 3, 3, 3, 3];
async function* source() {
  for (let i = 0; i < pages.length; i++) {
    yield { page: i + 1, items: pages[i] };
  }
}
(async () => {
  let count = 0, items = 0;
  for await (const p of source()) {
    count += 1;
    items += p.items;
  }
  console.log('pages ' + count);
  console.log('items ' + items);
  console.log('last page ' + pages.length);
})();
