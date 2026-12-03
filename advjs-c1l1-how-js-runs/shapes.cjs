function total(order) {
  return order.price * order.qty;
}

const a = { price: 100, qty: 2 };
const b = { price: 50, qty: 3 };
console.log(total(a), total(b));

const c = { price: 70 };
c.qty = 1;
console.log(total(c));
