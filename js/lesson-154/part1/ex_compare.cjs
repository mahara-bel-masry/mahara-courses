const { runSocket } = require('./ws_style.cjs');
const { runStream } = require('./sse_style.cjs');
const feed = ['message','message','drop','message','gap','message','drop','message','message'];
const w = runSocket(feed), s = runStream(feed);
console.log('cases=3');
console.log('same_received=' + (w.received === s.received));
console.log('ws_missed=' + w.missed);
console.log('sse_missed=' + s.missed);
console.log('summary=cases:3 ws_missed:' + w.missed + ' sse_missed:' + s.missed);
