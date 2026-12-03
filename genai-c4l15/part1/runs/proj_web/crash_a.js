// crash_a.js - the production run that produced logs/err_a.log.
const { charge } = require('./pay');
charge([{ price: 10, qty: 2 }, undefined]);
