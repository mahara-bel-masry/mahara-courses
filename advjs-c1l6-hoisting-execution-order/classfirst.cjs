try {
  const item = new Small();
} catch (e) {
  console.log(e.name, e.message);
}
class Small {
  constructor() {
    this.size = 'small';
  }
}
console.log(new Small().size);
