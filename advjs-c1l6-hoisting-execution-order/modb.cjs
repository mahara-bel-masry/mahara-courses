const a = require('./moda.cjs');
console.log('b sees', typeof a.aName);
module.exports = { bName: 'b value' };
