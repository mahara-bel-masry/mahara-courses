// proj_srv/shadow.js - two handlers claim the same route; the first match wins.
const http = require('http');
const table = [
  ['/pay', (req, res) => res.end('legacy pay')],
  ['/pay', (req, res) => res.end('new pay')],
];
const server = http.createServer((req, res) => {
  for (const [path, handler] of table) {
    if (req.url.startsWith(path)) { handler(req, res); return; }
  }
  res.statusCode = 404; res.end('missing');
});
server.listen(process.env.SRV_PORT || 0);
