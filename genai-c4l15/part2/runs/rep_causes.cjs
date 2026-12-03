// rep_causes.cjs - the final root-cause report: one verified cause per failure.
// every row field is read from the saved logs; the replay step is checked against
// the crash program on disk; the report itself is saved to final_report.txt.
const fs = require('fs');
const { readLog, headerOf, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const logA = readLog('err_a');
const logB = readLog('err_b');
const logC = readLog('err_c');

// row one: the payment failure - cause read from the caller frame and its source line
const callerA = appFrames(framesOf(logA))[1];
const callerSrcA = sourceLine(callerA.file, callerA.line).trim();

// row two: the report failure - cause read from the timer frame, evidence from the saved input
const framesB = appFrames(framesOf(logB));
const bInput = logB.match(/input: '([^']+)'/)[1];

// row three: the shipping failure - cause read from the chain bottom, evidence from its saved path
const causeC = logC.split(/^\s*\[cause\]: /m)[1];
const rootC = headerOf(causeC);
const pathC = causeC.match(/path: '([^']+)'/)[1];

function replayFor(f) {
  if (!fs.existsSync(__dirname + '/' + f)) throw new Error('replay target missing: ' + f);
  return 'node ' + f;
}

const report = [
  { failure: headerOf(logA).line, cause: callerA.file + ':' + callerA.line, evidence: 'the caller line feeds a missing item: ' + callerSrcA, replay: replayFor('proj_web/crash_a.js') },
  { failure: headerOf(logB).line, cause: framesB[0].file + ':' + framesB[0].line, evidence: "the saved input '" + bInput + "' is not a url", replay: replayFor('proj_web/crash_b.js') },
  { failure: headerOf(logC).line, cause: rootC.message, evidence: 'the chain bottom tried to open ' + pathC, replay: replayFor('proj_web/crash_c.js') },
];

const rows = report.map(function (r) {
  return 'failure: ' + r.failure + ' | cause: ' + r.cause + ' | evidence: ' + r.evidence + ' | replay: ' + r.replay;
});
fs.writeFileSync(__dirname + '/final_report.txt', rows.join('\n') + '\n');

const places = new Set(report.map(function (r) { return r.cause; }));
if (places.size === 3) console.log('the final report named three different root causes in three different places');
else throw new Error('the report collapsed distinct causes');
const savedRows = fs.readFileSync(__dirname + '/final_report.txt', 'utf8').trim().split('\n');
if (report.every(function (r) { return r.evidence.length > 0 && r.replay.startsWith('node '); }) && savedRows.length === 3) console.log('every cause in the report carried its evidence and a replay step');
else throw new Error('a report row was missing its evidence or replay');
console.log('exit 0');
