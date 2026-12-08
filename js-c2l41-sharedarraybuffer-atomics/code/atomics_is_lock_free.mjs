console.log('one byte:', Atomics.isLockFree(1));
console.log('four bytes:', Atomics.isLockFree(4));
console.log('eight bytes:', Atomics.isLockFree(8));
