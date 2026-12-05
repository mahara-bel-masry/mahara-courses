const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));

const winner = await Promise.race([later('slow', 30), later('fast', 10), later('middle', 20)]);

console.log('race winner:', winner);
