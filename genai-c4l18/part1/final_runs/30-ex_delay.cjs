const http = require('http');
const server = require('../proj/server.js');

function get(port, p) {
  return new Promise(function (resolve, reject) {
    const t0 = Date.now();
    http.get({ host: '127.0.0.1', port: port, path: p }, function (res) {
      let body = '';
      res.on('data', function (c) { body += c; });
      res.on('end', function () { resolve({ ms: Date.now() - t0, body: body, status: res.statusCode }); });
    }).on('error', reject);
  });
}

(async function () {
  const srv = await server.start(8125);
  const first = await get(8125, '/items');
  const second = await get(8125, '/items');
  srv.close();
  const items = JSON.parse(first.body).length;
  console.log('configured_first_ms=' + server.FIRST_DELAY_MS);
  console.log('configured_next_ms=' + server.NEXT_DELAY_MS);
  console.log('measured_first_over_300=' + (first.ms >= 300));
  console.log('measured_second_under_200=' + (second.ms < 200));
  console.log('items=' + items);
  console.log('status=' + first.status);
})();
