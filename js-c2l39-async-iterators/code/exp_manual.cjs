async function* source() {
  for (let i = 1; i <= 3; i++) yield i;
}
(async () => {
  const it = source();
  const a = await it.next();
  const b = await it.next();
  const c = await it.next();
  const d = await it.next();
  console.log('value1 ' + a.value);
  console.log('done1 ' + a.done);
  console.log('value3 ' + c.value);
  console.log('done4 ' + d.done);
  console.log('steps 4');
})();
