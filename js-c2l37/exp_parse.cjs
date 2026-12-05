const http = require('node:http');
const srv = http.createServer((req, res) => {
  res.writeHead(200, { 'content-type': 'application/json' });
  res.end('not json');
});
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port;
  const res = await fetch('http://127.0.0.1:' + port + '/bad');
  const text = await res.text();
  console.log('status ' + res.status);
  console.log('text ' + text);
  try {
    JSON.parse(text);
    console.log('parsed ok');
  } catch (e) {
    console.log('parse error ' + e.name);
  }
  srv.close();
});
