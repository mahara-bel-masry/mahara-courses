export function groupBy(items, keyFn) {
  const out = {};
  items.forEach((item, index) => {
    const key = keyFn(item, index);
    if (!Object.hasOwn(out, key)) out[key] = [];
    out[key].push(item);
  });
  return out;
}
