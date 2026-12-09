var TAX_RATE = 0.14;

function legacyTotal(items) { return items.reduce(function (s, it) { return s + it.price * it.qty; }, 0); }

module.exports = { legacyTotal, TAX_RATE };
