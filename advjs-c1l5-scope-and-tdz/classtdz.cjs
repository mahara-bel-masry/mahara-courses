try {
  const item = new Box();
  console.log(item);
} catch (e) {
  console.log(e.name, e.message);
}
class Box {
  constructor() {
    this.size = 'small';
  }
}
console.log(new Box().size);
