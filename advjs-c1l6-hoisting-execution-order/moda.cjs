const b = require('./modb.cjs');
const aName = 'a value';
console.log(aName, b.bName);
module.exports = { aName };
