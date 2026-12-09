'use strict';
function score(item) {
  const raw = (item.impact * item.frequency) / item.effort;
  return Math.round(raw * 100) / 100;
}
const ITEMS = [
  { id: 'debt-1', title: 'no tests on the release script', impact: 3, frequency: 3, effort: 2 },
  { id: 'debt-2', title: 'duplicate date helpers', impact: 2, frequency: 2, effort: 1 },
  { id: 'debt-3', title: 'one file holds the whole gate', impact: 2, frequency: 3, effort: 3 },
  { id: 'debt-4', title: 'old parser kept for one caller', impact: 1, frequency: 1, effort: 2 },
  { id: 'debt-5', title: 'no retry on the report job', impact: 3, frequency: 2, effort: 1 },
];
module.exports = { score, ITEMS };
