const { el, text } = require('./dom');
function list(id, items) {
  const rows = items.map(function (t) {
    return el('li', { 'data-testid': 'row' }, [text(String(t))]);
  });
  return el('ul', { 'data-testid': id }, rows);
}
module.exports = { list: list };
