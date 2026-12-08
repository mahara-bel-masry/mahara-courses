const { report, compare, newValues } = require('../proj/report');
const { list } = require('../proj/list');

function rowsOf(items) {
  return list('list', items).findAll('row').map(function (r) { return r.textContent(); });
}

function show(name, beforeItems, afterItems) {
  const b = report(rowsOf(beforeItems));
  const a = report(rowsOf(afterItems));
  const d = compare(b, a);
  const d2 = compare(report(rowsOf(beforeItems)), report(rowsOf(afterItems)));
  const first = d[0];
  const last = d[d.length - 1];
  console.log('# case: ' + name);
  console.log('before=' + b.length);
  console.log('after=' + a.length);
  console.log('changed=' + d.length);
  console.log('index=' + first.index);
  console.log('from=' + first.from);
  console.log('to=' + first.to);
  console.log('last_index=' + last.index);
  console.log('last_from=' + last.from);
  console.log('last_to=' + last.to);
  console.log('newvalues=' + newValues(b, a));
  console.log('list=' + a.join(','));
  console.log('repeat=' + (JSON.stringify(d2) === JSON.stringify(d) ? 'identical' : 'different'));
}

const before = report(['one', 'two', 'three']);
const after = report(['one', 'TWO', 'three']);
const diff = compare(before, after);
console.log('before=' + before.length);
console.log('after=' + after.length);
console.log('changed=' + diff.length);
console.log('index=' + diff[0].index);
console.log('from=' + diff[0].from);
console.log('to=' + diff[0].to);
console.log('verdict=' + (diff.length === 0 ? 'same' : 'different'));

const five = ['one', 'two', 'three', 'four', 'five'];
const twenty = [];
for (let i = 1; i <= 20; i += 1) { twenty.push('line' + String(i)); }

show('insert-in-middle', five, ['one', 'new', 'two', 'three', 'four', 'five']);
show('append-at-end', five, ['one', 'two', 'three', 'four', 'five', 'five']);
show('insert-at-head', five, ['new', 'one', 'two', 'three', 'four', 'five']);
show('insert-at-head-20', twenty, ['new'].concat(twenty));
