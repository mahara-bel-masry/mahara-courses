const { list } = require('../proj/list');
const items = ['one', 'two', 'three', 'four', 'five'];
const root = list('list', items);
const rows = root.findAll('row');
console.log('rows=' + rows.length);
console.log('first_text=' + rows[0].textContent());
console.log('last_text=' + rows[rows.length - 1].textContent());
console.log('list_testid=' + root.getAttribute('data-testid'));
