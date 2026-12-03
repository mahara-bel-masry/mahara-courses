// exp_root.cjs - the top message of a chained error names the failure, and
// answering from it alone misses the root cause at the bottom.
const { readLog, headerOf } = require('./trace_lib.cjs');
const log = readLog('err_c');
const top = headerOf(log);
const parts = log.split(/^\s*\[cause\]: /m);
const root = headerOf(parts[1] || '');
if (!/ENOENT/.test(top.message) && /shipping failed/.test(top.message)) console.log('failing the top message blamed shipping while the root cause hid below');
else throw new Error('top message was not the saved one');
if (parts.length === 2 && /ENOENT/.test(root.message) && /fragile/.test(root.message)) console.log('the fix is walking the cause chain to the bottom message');
else throw new Error('the chain was not the saved one');
console.log('exit 0');
