// an_pay.cjs - full read of the payment crash: crash line first, then the caller that fed it.
const { readLog, headerOf, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const log = readLog('err_a');
const top = headerOf(log);
const frames = appFrames(framesOf(log));
const crash = frames[0];
const caller = frames[1];
const crashSrc = sourceLine(crash.file, crash.line);
const callerSrc = sourceLine(caller.file, caller.line);
if (top.type === 'TypeError' && crash.file === 'app/proj_web/pay.js' && crash.line === 4 && /it\.price/.test(crashSrc) && caller.file === 'app/proj_web/crash_a.js' && /undefined/.test(callerSrc)) console.log('the payment session read the crash line then the caller that fed it');
else throw new Error('the payment session did not match the saved trace');
if (crash.file + ':' + crash.line !== caller.file + ':' + caller.line && /undefined/.test(callerSrc)) console.log('the root cause was the missing item born one frame below the crash');
else throw new Error('the root cause was not where the session found it');
console.log('exit 0');
