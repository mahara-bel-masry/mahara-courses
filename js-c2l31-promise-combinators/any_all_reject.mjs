const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

try {
  await Promise.any([fail('mirror one failed', 10), fail('mirror two failed', 20)]);
} catch (err) {
  console.log('error name:', err.name);
  console.log('is aggregate:', err instanceof AggregateError);
  console.log('errors count:', err.errors.length);
  console.log('errors messages:', err.errors.map((e) => e.message).join('>'));
}
