const money = { valueOf: () => 7, toString: () => 'seven' };
console.log(money + 1, money * 2);
console.log(String(money), `${money}`);
