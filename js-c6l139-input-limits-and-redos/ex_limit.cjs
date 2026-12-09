const limit = require('./limit.cjs');
const long = 'a'.repeat(limit.MAX + 50);
const short = 'hello world';
console.log('max_input_len=' + limit.MAX);
console.log('long_rejected=' + (limit.tooLong(long) ? 1 : 0));
console.log('short_accepted=' + (limit.tooLong(short) ? 0 : 1));
