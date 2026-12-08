const cfg = require('../proj/config.js');
const { launch, sleep } = require('../proj/cdp.js');
(async function () {
  const srv = require('../proj/server.js');
  const server = await srv.start(cfg.port);
  const cdp = await launch(9342);
  await cdp.send('Runtime.enable');
  await cdp.send('Page.enable');
  await cdp.send('Profiler.enable');
  await cdp.send('Profiler.startPreciseCoverage', { callCount: true, detailed: true });
  await cdp.send('Page.navigate', { url: cfg.url });
  await sleep(1500);
  const cov = await cdp.send('Profiler.takePreciseCoverage');
  const scripts = cov.result.result.filter(function (s) { return s.url.indexOf('app.js') >= 0 || s.url.indexOf('probe.js') >= 0; });
  let used = 0;
  let total = 0;
  scripts.forEach(function (s) {
    s.functions.forEach(function (f) {
      f.ranges.forEach(function (r) { total += r.endOffset - r.startOffset; if (r.count > 0) { used += r.endOffset - r.startOffset; } });
    });
  });
  const unused = scripts.filter(function (s) {
    let u = 0;
    s.functions.forEach(function (f) { f.ranges.forEach(function (r) { if (r.count === 0) { u += r.endOffset - r.startOffset; } }); });
    return u > 0;
  });
  cdp.close();
  server.close();
  console.log('exit_code=0');
  console.log('scripts_measured=' + scripts.length);
  console.log('total_bytes=' + total);
  console.log('used_bytes=' + used);
  console.log('used_ratio_ge_half=' + (used * 2 >= total ? 'yes' : 'no'));
  console.log('scripts_with_unused=' + unused.length);
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); });
