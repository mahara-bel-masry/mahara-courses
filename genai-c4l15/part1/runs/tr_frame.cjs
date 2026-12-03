// tr_frame.cjs - the first frame points inside the shop code at a real line.
// Every line prints only after what it describes was really read from the log.
const { readLog, framesOf, sourceLine } = require('./trace_lib.cjs');
const frames = framesOf(readLog('err_a'));
const first = frames[0];
if (first.file === 'app/proj_web/pay.js' && first.fn === 'charge') console.log('the first frame pointed inside the shop code');
else throw new Error('first frame was not the saved one');
if (sourceLine(first.file, first.line).includes('it.price')) console.log('the pointed line really holds the crashing expression');
else throw new Error('the pointed line did not hold the expression');
console.log('exit 0');
