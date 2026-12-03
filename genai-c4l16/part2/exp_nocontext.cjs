'use strict';
// measured mistake three of the session: an error line with no order field
const buf = [];
buf.push(JSON.stringify({ level: 'error', msg: 'payment declined' }) + '\n');
if ('orderId' in JSON.parse(buf[0])) throw new Error('the line secretly carried context');
const orders = ['ord-4', 'ord-5', 'ord-6'];
const attributable = orders.filter(function (id) { return buf[0].indexOf(id) !== -1; });
if (attributable.length !== 0) throw new Error('the failing order was somehow known');
console.log('failing the error line carried no order field and the failing order stayed unknown');
const fixed = [];
fixed.push(JSON.stringify({ level: 'error', msg: 'payment declined', orderId: 'ord-5' }) + '\n');
if (JSON.parse(fixed[0]).orderId !== 'ord-5') throw new Error('the fix did not attach the field');
console.log('the fix is attaching the shared order field to every error line');
