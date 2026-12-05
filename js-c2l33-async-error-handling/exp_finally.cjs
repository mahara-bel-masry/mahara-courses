async function run() {
  try {
    throw new Error('boom');
  } catch (e) {
    console.log('caught', e.message);
  } finally {
    console.log('finally ran');
  }
}
run().then(() => console.log('done after finally'));
