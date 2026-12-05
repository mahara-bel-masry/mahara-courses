function step1(next) { console.log('step one'); next(); }
function step2(next) { console.log('step two'); next(); }
function step3(next) { console.log('step three'); next(); }
step1(() => step2(() => step3(() => console.log('chain end'))));
