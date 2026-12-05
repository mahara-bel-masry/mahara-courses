const results = await Promise.allSettled([Promise.resolve('saved'), Promise.reject(new Error('disk full'))]);

console.log('first keys:', Object.keys(results[0]).join(','));
console.log('second keys:', Object.keys(results[1]).join(','));
