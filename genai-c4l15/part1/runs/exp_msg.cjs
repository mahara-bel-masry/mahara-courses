// exp_msg.cjs - naming the culprit from the header message alone fails;
// the frames carry the place. Lines print only when the failure is real.
const { readLog, headerOf, framesOf } = require('./trace_lib.cjs');
const log = readLog('err_a');
const h = headerOf(log);
const messageNamesFile = /proj_web|\.js/.test(h.message);
if (!messageNamesFile) console.log('failing the message alone never named the file that owns the bug');
else throw new Error('the message unexpectedly named a file');
const first = framesOf(log)[0];
if (first.file === 'app/proj_web/pay.js') console.log('the fix is reading the first frame for the place, not the message');
else throw new Error('first frame was not the saved one');
console.log('exit 0');
