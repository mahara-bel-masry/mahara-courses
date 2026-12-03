// tr_head.cjs - the header of a saved trace carries the type and the message.
// Every line prints only after what it describes was really read from the log.
const { readLog, headerOf } = require('./trace_lib.cjs');
const h = headerOf(readLog('err_a'));
if (h.type === 'TypeError') console.log('the saved trace opened with the error type and message');
else throw new Error('header type was not the saved one');
if (/Cannot read properties of undefined/.test(h.message) && /price/.test(h.message)) console.log('the message named the missing property before any frame');
else throw new Error('header message was not the saved one');
console.log('exit 0');
