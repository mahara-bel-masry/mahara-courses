const { allowed, blocked } = require('./rum.cjs');
console.log('allowed=' + allowed().length);
console.log('blocked=' + blocked().length);
console.log('rule=consent_first');
