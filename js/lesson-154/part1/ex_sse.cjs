const { runStream } = require('./sse_style.cjs');
const feed = ['message','message','drop','message','gap','message','drop','message','message'];
const r = runStream(feed);
console.log('connects=' + r.connects);
console.log('reconnects=' + r.reconnects);
console.log('received=' + r.received);
console.log('missed=' + r.missed);
console.log('summary=connects:' + r.connects + ' received:' + r.received + ' missed:' + r.missed);
