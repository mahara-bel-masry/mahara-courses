// ship.js - loads the label template for an order before shipping it.
const fs = require('fs');
function ship(order) {
  try {
    return fs.readFileSync('./labels/' + order.kind + '.txt', 'utf8');
  } catch (err) {
    throw new Error('shipping failed for the ' + order.kind + ' order', { cause: err });
  }
}
module.exports = { ship };
