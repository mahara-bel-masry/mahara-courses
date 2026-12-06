const http = require('node:http');
const srv = http.createServer((req, res) => {
  res.writeHead(200, { 'content-type': 'text/plain; charset=utf-8' });
  res.end('hello');
});
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port;
  const res = await fetch('http://127.0.0.1:' + port + '/ok');
  console.log('status ' + res.status);
  console.log('ok ' + res.ok);
  console.log('type ' + res.headers.get('content-type').split(';')[0]);
  console.log('body ' + (await res.text()));
  srv.close();
});
