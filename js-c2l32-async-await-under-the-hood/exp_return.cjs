async function value() {
  return 'value ok';
}
value().then((v) => console.log('then got', v));
console.log('sync done');
