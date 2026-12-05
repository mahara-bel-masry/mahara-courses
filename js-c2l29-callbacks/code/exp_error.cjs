process.on('uncaughtException', (e) => console.log('uncaught', e.message));
try {
  setTimeout(() => { throw new Error('boom'); }, 0);
} catch (e) {
  console.log('caught', e.message);
}
setTimeout(() => console.log('after error'), 20);
