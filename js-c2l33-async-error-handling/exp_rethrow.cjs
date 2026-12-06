async function inner() {
  try {
    throw new Error('boom');
  } catch (e) {
    throw new Error('wrapped ' + e.message);
  }
}
inner().catch((e) => console.log('outer caught', e.message));
console.log('sync end');
