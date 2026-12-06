const http = require('node:http');
const srv = http.createServer((req, res) => res.end('x'));
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port;
  await new Promise((r) => srv.close(r));
  try {
    await fetch('http://127.0.0.1:' + port + '/gone');
    console.log('no error');
  } catch (e) {
    console.log('error ' + e.name);
    console.log('cause ' + (e.cause && e.cause.code));
  }
});
