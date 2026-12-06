const c = new AbortController();
console.log('before abort:', c.signal.aborted);
c.abort('user left');
console.log('after abort:', c.signal.aborted);
console.log('reason:', String(c.signal.reason));
