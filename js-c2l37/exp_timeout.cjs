const http = require('node:http');
const srv = http.createServer((req, res) => {
  setTimeout(() => { res.writeHead(200); res.end('late'); }, 300);
});
srv.listen(0, '127.0.0.1', async () => {
  const port = srv.address().port;
  try {
    await fetch('http://127.0.0.1:' + port + '/slow', { signal: AbortSignal.timeout(40) });
    console.log('no error');
  } catch (e) {
    console.log('error ' + e.name);
    console.log('aborted ' + (e.name === 'TimeoutError' || e.name === 'AbortError'));
  }
  srv.close();
});
