const price = { rice: 30 };
document.getElementById('add').addEventListener('click', async () => {
  const payload = { product: 'rice', count: 2 };
  const res = await fetch('/api/cart', { method: 'POST', body: JSON.stringify(payload) });
  const data = await res.json();
  document.getElementById('status').textContent = data.ok ? 'added' : 'rejected';
});
