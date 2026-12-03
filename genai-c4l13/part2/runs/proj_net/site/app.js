const products = [{ name: 'rice', price: 30 }, { name: 'tea', price: 10 }, { name: 'soap', price: 15 }];
const list = document.getElementById('products');
for (const p of products) {
  const li = document.createElement('li');
  li.textContent = p.name + ' ' + p.price;
  list.appendChild(li);
}
console.log('shop ready with ' + products.length + ' products');
document.getElementById('add').addEventListener('click', async () => {
  const res = await fetch('/api/cart', { method: 'POST', body: JSON.stringify({ item: 'rice', qty: 2 }) });
  const data = await res.json();
  document.getElementById('status').textContent = data.ok ? 'added' : 'rejected';
});
