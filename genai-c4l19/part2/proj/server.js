const http = require('http');
const fs = require('fs');
const path = require('path');
const cfg = require('./config.js');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8' };
function start(port) {
  const server = http.createServer(function (req, res) {
    const name = req.url === '/' ? 'page.html' : req.url.replace(/^\//, '');
    const file = path.join(__dirname, name);
    if (!fs.existsSync(file)) { res.writeHead(404, { 'content-type': 'text/plain' }); res.end('not found'); return; }
    const body = fs.readFileSync(file);
    const send = function () {
      res.writeHead(200, { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream' });
      res.end(body);
    };
    if (name === 'data.json' || name === 'slow.json') { setTimeout(send, 120); return; }
    send();
  });
  return new Promise(function (resolve) {
    server.listen(port, '127.0.0.1', function () { resolve(server); });
  });
}
module.exports = { start: start };
if (require.main === module) { start(Number(process.argv[2]) || cfg.port).then(function () { console.log('listening'); }); }
