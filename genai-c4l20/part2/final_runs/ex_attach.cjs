// التجربة الأولى: الاتصال بinspector Node على العنوان المحلي وقراية نسخة التشغيل.
const path = require('path');
const cdp = require(path.join(__dirname, '..', 'proj', 'cdp.js'));

(async function () {
  const s = await cdp.launch();
  const ver = await s.send('Runtime.evaluate', { expression: 'process.version', returnByValue: true });
  await s.send('Runtime.enable');
  const dbg = await s.send('Debugger.enable');
  await cdp.sleep(300);
  const scripts = s.drain('Debugger.scriptParsed');
  const main = await s.send('Runtime.evaluate', { expression: 'process.argv[1].split("/").pop()', returnByValue: true });
  const local = s.url.indexOf('ws://127.0.0.1:') === 0;
  const handler = scripts.some(function (p) { return /handler\.js$/.test(p.url); });
  console.log('exit_code=0');
  console.log('node_version=' + ver.result.result.value);
  console.log('inspector_url_local=' + (local ? 'yes' : 'no'));
  console.log('debugger_enabled=' + (dbg.result && dbg.result.debuggerId ? 'yes' : 'no'));
  console.log('scripts_seen=' + scripts.length);
  console.log('handler_script=' + (handler ? 'yes' : 'no'));
  console.log('main_module=' + main.result.result.value);
  console.log('listening_line=' + (s.listening.indexOf('listening 127.0.0.1:') >= 0 ? 'yes' : 'no'));
  s.close();
})().catch(function (e) { console.log('exit_code=1'); console.log('error=' + e.message); process.exit(0); });
