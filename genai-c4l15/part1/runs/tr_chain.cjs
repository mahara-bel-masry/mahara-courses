// tr_chain.cjs - the top message names the failure; the cause names the root.
// Every line prints only after what it describes was really read from the log.
const { readLog, headerOf } = require('./trace_lib.cjs');
const log = readLog('err_c');
const top = headerOf(log);
if (top.message === 'shipping failed for the fragile order') console.log('the top message named the failure not the cause');
else throw new Error('top message was not the saved one');
const parts = log.split(/^\s*\[cause\]: /m);
const root = headerOf(parts[1] || '');
if (parts.length === 2 && /ENOENT/.test(root.message)) console.log('the root cause waited at the bottom of the chain');
else throw new Error('the chain was not the saved one');
console.log('exit 0');
