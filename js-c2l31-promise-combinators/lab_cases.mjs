const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));
const out = {};

const allOk = await Promise.all([later('a', 20), later('b', 10)]);
out.all = allOk.join('>');

let allMessage = '';
try {
  await Promise.all([later('a', 10), fail('b failed', 20)]);
} catch (err) {
  allMessage = err.message;
}
out.allReject = allMessage;

const settled = await Promise.allSettled([later('a', 10), fail('b failed', 20)]);
out.settled = settled.map((r) => r.status).join(',');

out.any = await Promise.any([fail('a failed', 10), later('b', 20)]);

let anyErrors = 0;
try {
  await Promise.any([fail('a failed', 10), fail('b failed', 20)]);
} catch (err) {
  anyErrors = err.errors.length;
}
out.anyErrors = anyErrors;

out.race = await Promise.race([later('slow', 20), later('fast', 10)]);

let raceMessage = '';
try {
  await Promise.race([later('slow', 20), fail('early', 10)]);
} catch (err) {
  raceMessage = err.message;
}
out.raceReject = raceMessage;

let tryMessage = '';
await Promise.try(() => { throw new Error('sync failure'); }).catch((err) => { tryMessage = err.message; });
out.tryThrow = tryMessage;

console.log('stage all:', out.all);
console.log('stage all reject:', out.allReject);
console.log('stage allSettled:', out.settled);
console.log('stage any:', out.any);
console.log('stage any errors:', out.anyErrors);
console.log('stage race:', out.race);
console.log('stage race reject:', out.raceReject);
console.log('stage try throw:', out.tryThrow);
