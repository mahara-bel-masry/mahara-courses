const { list } = require('../proj/list');
const root = list('list', ['one', 'two', 'three', 'four', 'five']);
const rows = root.findAll('row');
const texts = rows.map(function (r) { return r.textContent(); });
const absent = root.findAll('absent');
console.log('found=' + rows.length);
console.log('order=' + texts.join(','));
console.log('missing=' + (absent.length === 0 ? 'none' : absent.length));
