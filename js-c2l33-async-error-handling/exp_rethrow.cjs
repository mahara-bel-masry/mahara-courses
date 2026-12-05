async function inner() {
  try {
    throw new Error('boom');
  } catch (e) {
    throw e;
  }
}
inner().catch((e) => console.log('outer caught', e.message));
console.log('sync end');
