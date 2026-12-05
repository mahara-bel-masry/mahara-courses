process.on('unhandledRejection', (e) => console.log('unhandled caught', e.message));
Promise.reject(new Error('boom'));
console.log('script end');
