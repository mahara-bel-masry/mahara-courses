'use strict';
const { grow } = require('./interest.cjs');
const steps = grow(10, 0.2, 4);
console.log(`months=${steps.length}`);
console.log(`steps=${steps.join(',')}`);
console.log(`start=10`);
console.log(`end=${steps[steps.length - 1]}`);
