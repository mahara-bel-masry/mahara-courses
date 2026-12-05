const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

try {
  const winner = await Promise.race([later('data', 30), fail('early failure', 10)]);
  console.log('race winner:', winner);
} catch (err) {
  console.log('race rejected with:', err.message);
}
