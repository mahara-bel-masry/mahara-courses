'use strict';
const fs = require('fs');
const path = require('path');
const c = require('./crp.cjs');
const html = c.readHtml();
const before = c.summarize(c.resources(html), html);
const patched = html.replace('<script src="app.js"></script>', '<script defer src="app.js"></script>')
  .replace('<script src="extra.js"></script>', '<script defer src="extra.js"></script>');
const after = c.summarize(c.resources(patched), patched);
console.log('blocking_before=' + before.blocking.length);
console.log('blocking_after=' + after.blocking.length);
console.log('deferred_after=' + after.deferred.length);
console.log('html_changed_in_memory_only=' + (patched !== html));
console.log('file_on_disk_unchanged=' + (fs.readFileSync(path.join(c.DIR, 'index.html'), 'utf8') === html));
console.log('chain_after=' + c.chain(c.resources(patched)));
