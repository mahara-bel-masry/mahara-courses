// tr_app.cjs - library frames sit on top; the first shop frame names the timer.
// Every line prints only after what it describes was really read from the log.
const { readLog, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const frames = framesOf(readLog('err_b'));
const app = appFrames(frames);
if (frames[0].file.startsWith('node:internal') && app[0].file === 'app/proj_web/report.js') console.log('the top frames belonged to the library not the shop');
else throw new Error('the frame order was not the saved one');
if (app[0].fn === 'Timeout._onTimeout' && sourceLine(app[0].file, app[0].line).includes('new URL')) console.log('the first shop frame sat under a timer callback name');
else throw new Error('the first shop frame was not the saved one');
console.log('exit 0');
