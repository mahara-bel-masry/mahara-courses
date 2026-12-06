const http = require('node:http');
const srv = http.createServer((req, res) => {
  res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' });
  res.end('missing');
});
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port;
  const res = await fetch('http://127.0.0.1:' + port + '/nope');
  console.log('status ' + res.status);
  console.log('ok ' + res.ok);
  console.log('body ' + (await res.text()));
  console.log('read after 404 ' + 'yes');
  srv.close();
});
