'use strict';
const fs = require('node:fs');
const report = JSON.parse(fs.readFileSync('./proj/report.json', 'utf8'));

const experiments = report.experiments.length;
const checks = report.experiments.reduce((n, e) => n + e.checks, 0);
const failures = report.experiments.reduce((n, e) => n + e.failures, 0);
const renders = report.experiments.reduce((n, e) => n + (e.rendered_items || 0), 0);

console.log('experiments = ' + experiments);
console.log('checks = ' + checks);
console.log('failures = ' + failures);
console.log('rendered_items_total = ' + renders);
