const http = require('http');
const cfg = require('./config.js');
const handler = require('./handler.js');

const server = http.createServer(function (req, res) {
  const route = req.url.split('?')[0];
  let body;
  try {
    body = handler.handle(route);
  } catch (err) {
    res.writeHead(500, { 'content-type': 'application/json' });
    res.end(JSON.stringify({ error: err.message }));
    return;
  }
  res.writeHead(200, { 'content-type': 'application/json' });
  res.end(JSON.stringify(body));
});

server.listen(cfg.port, cfg.host, function () {
  console.log('listening ' + cfg.host + ':' + cfg.port);
});
