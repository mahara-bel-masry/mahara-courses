function report(items) {
  return items.map(String);
}
function compare(before, after) {
  const changed = [];
  const len = Math.max(before.length, after.length);
  for (let i = 0; i < len; i += 1) {
    if (before[i] !== after[i]) {
      changed.push({
        index: i,
        from: before[i] === undefined ? 'none' : before[i],
        to: after[i] === undefined ? 'none' : after[i]
      });
    }
  }
  return changed;
}
function newValues(before, after) {
  return after.filter(function (v) {
    return before.indexOf(v) === -1;
  }).length;
}
module.exports = { report: report, compare: compare, newValues: newValues };
