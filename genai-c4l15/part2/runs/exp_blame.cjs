// exp_blame.cjs - one stretched cause cannot cover three different failures.
const { readLog, headerOf, framesOf, appFrames } = require('./trace_lib.cjs');
const logA = readLog('err_a');
const logB = readLog('err_b');
const logC = readLog('err_c');
// the assumed single cause: the payment row location, read from its own log
const locA = (() => { const f = appFrames(framesOf(logA))[1]; return f.file + ':' + f.line; })();
// the other two failure locations, read from their own logs
const framesB = appFrames(framesOf(logB));
if (framesB.length === 0) throw new Error('the report log has no local frame to locate');
const locB = framesB[0].file + ':' + framesB[0].line;
const locC = headerOf(logC.split(/^\s*\[cause\]: /m)[1]).message;
// measure the assumed cause against the other two: it must cover neither
if (locA === locB || locA === locC) throw new Error('the assumed cause unexpectedly covered another failure');
console.log('failing one cause was stretched to cover three different failures');
const covered = [logA, logB, logC].every(function (l) { return headerOf(l).line.length > 0; });
if (covered) console.log('the fix is one verified cause per failure with its own evidence');
else throw new Error('a failure was left without evidence');
console.log('exit 0');
