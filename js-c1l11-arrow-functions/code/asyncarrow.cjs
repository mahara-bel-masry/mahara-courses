'use strict';
// arrow جوه method بتحافظ على this بعد await
const job = {
  id: 7,
  async run() {
    const before = this.id;
    const later = await Promise.resolve(1).then(() => this.id + 1);
    return [before, later];
  },
  start() {
    return Promise.resolve().then(function () {
      return typeof this;
    });
  },
};
job.run().then((r) => console.log(r));
job.start().then((t) => console.log(t));
