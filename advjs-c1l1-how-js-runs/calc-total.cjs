function calcTotal(items, tax) {
  let total = 0;
  for (const item of items) {
    total += item.price * item.qty;
  }
  return total + total * tax;
}

const cart = [
  { name: "keyboard", price: 250, qty: 1 },
  { name: "mouse", price: 120, qty: 2 },
];

console.log(calcTotal(cart, 0.14));
