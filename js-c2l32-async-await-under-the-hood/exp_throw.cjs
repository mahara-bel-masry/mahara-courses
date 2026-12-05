async function boom() {
  throw new Error('boom');
}
console.log('before call');
boom().catch((e) => console.log('caught', e.message));
console.log('after call');
