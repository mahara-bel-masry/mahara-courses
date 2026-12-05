const order = [];

order.push('before try');
const p = Promise.try(() => {
  order.push('inside function');
  return 'sync value';
});
order.push('after try');

const value = await p;
console.log('try value:', value);
console.log('is promise:', p instanceof Promise);
console.log('order value:', order.join('>'));
