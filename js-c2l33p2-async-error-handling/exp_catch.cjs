async function boom() {
  throw new Error('boom');
}
(async () => {
  try {
    await boom();
  } catch (e) {
    console.log('try caught', e.message);
  }
  console.log('after try');
})();
