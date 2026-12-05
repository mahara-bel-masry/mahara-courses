const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

const winner = await Promise.any([fail('mirror one failed', 10), later('mirror two', 30), later('mirror three', 20)]);

console.log('any winner:', winner);
