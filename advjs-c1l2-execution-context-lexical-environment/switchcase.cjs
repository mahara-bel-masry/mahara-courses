function label(kind) {
  switch (kind) {
    case "a":
      let shared = "declared in case a";
      return shared;
    case "b":
      return shared;
  }
}
console.log(label("a"));
try { console.log(label("b")); } catch (err) { console.log(err.name + ": " + err.message); }
