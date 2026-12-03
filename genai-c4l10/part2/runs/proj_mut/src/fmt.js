// Label formatting for receipts.
function label(name, price) {
  const n = name.trim();
  return n + ': ' + price;
}

module.exports = { label };
