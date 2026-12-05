const finished = [];
const later = (value, ms) => new Promise((resolve) => setTimeout(() => {
  finished.push(value);
  resolve(value);
}, ms));

const result = await Promise.all([later('slow', 30), later('fast', 10), later('middle', 20)]);

console.log('finish order:', finished.join('>'));
console.log('result order:', result.join('>'));
