'use strict';
// measured mistake two of the session: a log line per attempt inside a retry loop
function info(buf, msg, fields) { buf.push(JSON.stringify(Object.assign({ level: 'info', msg: msg }, fields)) + '\n'); }
const buf = [];
for (let attempt = 1; attempt <= 7; attempt++) info(buf, 'retry attempt', { orderId: 'ord-7', attempt: attempt });
if (buf.length !== 7) throw new Error('the flood did not happen');
console.log('failing one retry loop flooded the log with a line per attempt');
const fixed = [];
let attempts = 0;
for (let attempt = 1; attempt <= 7; attempt++) attempts++;
info(fixed, 'order processed after retries', { orderId: 'ord-7', attempts: attempts });
if (fixed.length !== 1 || JSON.parse(fixed[0]).attempts !== 7) throw new Error('the summary line is wrong');
console.log('the fix is one summary line after the loop with the attempts in a field');
