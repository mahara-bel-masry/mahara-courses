function pick(flag) {
  switch (flag) {
    case 'a':
      let value = 'from a';
      return value;
    case 'b':
      return 'from b';
  }
}
console.log(pick('a'));
console.log(pick('b'));
