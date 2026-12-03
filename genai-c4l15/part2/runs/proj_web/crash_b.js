// crash_b.js - the production run that produced logs/err_b.log.
const { schedule } = require('./report');
schedule('not a url');
setTimeout(() => {}, 50);
