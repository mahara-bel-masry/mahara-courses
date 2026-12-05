Promise.try(() => { throw new Error('sync boom'); }).catch((e) => console.log('try caught', e.message));
Promise.try(() => 'ok').then((v) => console.log('try value', v));
