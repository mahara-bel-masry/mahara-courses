const { list } = require('./list');
function suite(root) {
  return [
    { name: 'list_has_five_rows', run: function () { return root.findAll('row').length === 5; } },
    { name: 'first_row_is_one', run: function () { return root.findAll('row')[0].textContent() === 'one'; } },
    { name: 'last_row_is_five', run: function () { return root.findAll('row')[4].textContent() === 'five'; } },
    { name: 'list_testid_is_list', run: function () { return root.getAttribute('data-testid') === 'list'; } },
    { name: 'rows_keep_order', run: function () { return root.findAll('row').map(function (r) { return r.textContent(); }).join(',') === 'one,two,three,four,five'; } }
  ];
}
module.exports = { suite: suite };
