const slowLoad = new Promise((resolve) => setTimeout(() => resolve('data'), 50));
const timeout = new Promise((resolve, reject) => setTimeout(() => reject(new Error('timed out')), 20));

try {
  const value = await Promise.race([slowLoad, timeout]);
  console.log('loaded value:', value);
} catch (err) {
  console.log('timeout message:', err.message);
}
