const { keys, after, budgets } = require('./project.cjs');
const met = keys.filter(k => after[k] <= budgets[k]);
console.log('met=' + met.length);
console.log('missed=' + (keys.length - met.length));
