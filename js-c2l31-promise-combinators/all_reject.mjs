const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

try {
  await Promise.all([later('form', 10), fail('user failed', 20), fail('rows failed', 30), later('late', 40)]);
  console.log('all passed:', true);
} catch (err) {
  console.log('caught message:', err.message);
}
