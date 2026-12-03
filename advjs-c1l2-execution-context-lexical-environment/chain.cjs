const name = "global";
function outer() {
  const name = "outer";
  function middle() {
    const name = "middle";
    function inner() {
      console.log("inner sees:", name);
    }
    inner();
  }
  middle();
}
outer();
console.log("global sees:", name);
