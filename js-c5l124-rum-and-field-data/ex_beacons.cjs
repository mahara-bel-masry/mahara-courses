const { data, allowed, blocked } = require('./rum.cjs');
console.log('total=' + data.samples.length);
console.log('sent=' + allowed().length);
console.log('dropped=' + blocked().length);
