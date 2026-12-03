// proj_srv/server.js - tiny order server with deliberate bugs for the lesson.
const http = require('http');
const cart = require('./cart.js');
function total(items) {
  return items.reduce((acc, it) => acc + it.price * it.qty, '');
}
const routes = {
  '/health': (req, res) => res.end('ok'),
  '/total': (req, res) => {
    const t = total(cart.items);
    const label = 'total';
    res.end(label + ': ' + t);
  },
  '/small': (req, res) => {
    const t = total(cart.small);
    res.end('total: ' + t);
  },
  '/boom': (req, res) => {
    throw new Error('boom route failed');
  },
  '/spin': (req, res) => {
    console.log('spin: log planted before the loop');
    let x = 0;
    for (;;) { x += 1; if (x < 0) break; }
    console.log('spin: log planted after the loop');
    res.end('spun ' + x);
  },
};
const server = http.createServer((req, res) => {
  const handler = routes[req.url];
  if (!handler) { res.statusCode = 404; res.end('missing'); return; }
  handler(req, res);
});
server.listen(process.env.SRV_PORT || 0);
