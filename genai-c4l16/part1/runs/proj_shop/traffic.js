'use strict';
// the fixed order stream every script in this lesson runs against:
// one normal order, one empty order that fails, one free order that needs review
module.exports = [
  { id: 'ord-1', items: 2, price: 50, card: '4111111111111111' },
  { id: 'ord-2', items: 0, price: 30, card: '4111111111111111' },
  { id: 'ord-3', items: 1, price: 0, card: '5500005555555559' },
];
