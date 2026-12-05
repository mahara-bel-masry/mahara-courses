function add(a, b) {
  return Promise.resolve(a + b);
}

const sum = await Promise.try(add, 2, 3);
console.log('sum value:', sum);

const plain = await Promise.try((x) => x + ' echoed', 'form');
console.log('plain value:', plain);
