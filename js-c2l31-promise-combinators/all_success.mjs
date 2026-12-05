const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));

const result = await Promise.all([later('form', 30), later('user', 10), later('rows', 20)]);

console.log('all result:', result.join(','));
console.log('result length:', result.length);
console.log('is array:', Array.isArray(result));
