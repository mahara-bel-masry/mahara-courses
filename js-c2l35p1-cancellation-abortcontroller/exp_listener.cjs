let fired = 0;
const c = new AbortController();
c.signal.addEventListener('abort', () => { fired += 1; });
c.signal.addEventListener('abort', () => { fired += 10; });
console.log('fired before:', fired);
c.abort();
console.log('fired after:', fired);
console.log('aborted:', c.signal.aborted);
