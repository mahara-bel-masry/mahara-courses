const http = require('http');
const fs = require('fs');
const path = require('path');

const ITEMS = ['one', 'two', 'three', 'four', 'five'];
const FIRST_DELAY_MS = 400;
const NEXT_DELAY_MS = 40;
let hits = 0;

function start(port) {
  const page = fs.readFileSync(path.join(__dirname, 'page.html'));
  const server = http.createServer(function (req, res) {
    if (req.url === '/items') {
      const delay = hits === 0 ? FIRST_DELAY_MS : NEXT_DELAY_MS;
      hits += 1;
      setTimeout(function () {
        res.writeHead(200, { 'content-type': 'application/json; charset=utf-8' });
        res.end(JSON.stringify(ITEMS));
      }, delay);
      return;
    }
    if (req.url !== '/') {
      res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' });
      res.end('not found');
      return;
    }
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
    res.end(page);
  });
  return new Promise(function (resolve) {
    server.listen(port, '127.0.0.1', function () { resolve(server); });
  });
}

module.exports = { start: start, ITEMS: ITEMS, FIRST_DELAY_MS: FIRST_DELAY_MS, NEXT_DELAY_MS: NEXT_DELAY_MS };

if (require.main === module) {
  start(Number(process.argv[2] || 8124)).then(function (server) {
    console.log('listening=' + server.address().port);
  });
}
