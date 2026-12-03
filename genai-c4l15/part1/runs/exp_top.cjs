// exp_top.cjs - the top frame of an async library error is library code no
// shop edit can reach; the first shop frame is where reading starts.
const { readLog, framesOf, appFrames } = require('./trace_lib.cjs');
const frames = framesOf(readLog('err_b'));
const app = appFrames(frames);
if (frames[0].file.startsWith('node:internal') && frames[0].fn === 'new URL') console.log('failing the top frame was library code that no shop edit can reach');
else throw new Error('top frame was not the saved one');
if (app[0].file === 'app/proj_web/report.js') console.log('the fix is skipping library frames to the first shop frame');
else throw new Error('first shop frame was not the saved one');
console.log('exit 0');
