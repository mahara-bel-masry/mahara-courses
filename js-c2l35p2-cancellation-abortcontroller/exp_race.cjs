const slow = new Promise((resolve) => setTimeout(() => { console.log('slow still finished'); resolve('slow'); }, 150));
const timer = new Promise((resolve) => setTimeout(() => resolve('timer'), 50));
Promise.race([slow, timer]).then((winner) => console.log('winner:', winner));
