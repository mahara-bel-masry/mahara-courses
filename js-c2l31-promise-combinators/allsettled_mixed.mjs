const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

const results = await Promise.allSettled([later('form', 10), fail('user failed', 20), later('rows', 30)]);

console.log('settled count:', results.length);
for (const item of results) {
  if (item.status === 'fulfilled') console.log('fulfilled value:', item.value);
  else console.log('rejected reason:', item.reason.message);
}
console.log('statuses:', results.map((r) => r.status).join(','));
