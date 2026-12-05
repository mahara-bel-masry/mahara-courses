function readUser(cb) { cb(null, 'user'); }
function readOrders(user, cb) { cb(new Error('orders failed')); }
function readItems(orders, cb) { cb(null, 'items'); }
readUser((err, user) => {
  if (err) { console.log('error user'); return; }
  console.log('user ok');
  readOrders(user, (err2, orders) => {
    if (err2) { console.log('error orders', err2.message); return; }
    console.log('orders ok');
    readItems(orders, (err3, items) => {
      if (err3) { console.log('error items'); return; }
      console.log('items ok');
    });
  });
});
