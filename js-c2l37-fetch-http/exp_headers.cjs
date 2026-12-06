const http = require('node:http');
const srv = http.createServer((req, res) => {
  res.writeHead(200, { 'content-type': 'application/json', 'x-trace': 'abc' });
  res.end(JSON.stringify({ id: 7, name: 'sara' }));
});
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port;
  const res = await fetch('http://127.0.0.1:' + port + '/json');
  console.log('type ' + res.headers.get('content-type'));
  console.log('trace ' + res.headers.get('x-trace'));
  const data = await res.json();
  console.log('id ' + data.id);
  console.log('name ' + data.name);
  srv.close();
});
