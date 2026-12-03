// Cart page behavior: render pinned items, wire filter, sort, lazy add, reset.
(function () {
  var ITEMS = [
    { name: 'tea', price: 10, qty: 2 },
    { name: 'rice', price: 30, qty: 1 },
    { name: 'soap', price: 15, qty: 3 }
  ];
  var EXTRA = { name: 'sugar', price: 20, qty: 1 };
  var items = ITEMS.slice();
  var cart = document.getElementById('cart');
  var total = document.getElementById('total');
  var empty = document.getElementById('empty');

  function money(n) { return n + ' EGP'; }

  function render() {
    cart.innerHTML = '';
    items.forEach(function (it) {
      var li = document.createElement('li');
      li.className = 'cart-line';
      li.textContent = it.name + ' x' + it.qty + ' = ' + money(it.price * it.qty);
      cart.appendChild(li);
    });
    var sum = items.reduce(function (s, it) { return s + it.price * (it.qty - 1); }, 0);
    total.textContent = 'total: ' + money(sum);
    empty.hidden = items.length > 0;
  }

  document.getElementById('filter').addEventListener('input', function (e) {
    var t = e.target.value.trim().toLowerCase();
    Array.prototype.forEach.call(cart.children, function (li) {
      li.hidden = li.textContent.toLowerCase().indexOf(t) === -1;
    });
  });

  document.getElementById('sort').addEventListener('click', function () {
    items = items.slice().sort(function (a, b) { return a.price - b.price; });
    render();
  });

  document.getElementById('more').addEventListener('click', function () {
    setTimeout(function () {
      items = items.concat([EXTRA]);
      render();
    }, 300);
  });

  document.getElementById('reset').addEventListener('click', function () {
    items = ITEMS.slice();
    render();
  });

  render();
})();
