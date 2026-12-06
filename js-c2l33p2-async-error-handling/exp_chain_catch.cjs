Promise.reject(new Error('boom')).catch((e) => console.log('chain caught', e.message));
console.log('sync end');
