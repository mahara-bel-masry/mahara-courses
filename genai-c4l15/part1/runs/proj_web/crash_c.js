// crash_c.js - the production run that produced logs/err_c.log.
const { ship } = require('./ship');
ship({ kind: 'fragile' });
