function makeService({ clock, client, store }) {
  return {
    run() {
      let now = clock.start;
      let advanced = 0;
      clock.steps.forEach((step) => {
        now += step;
        advanced += step;
      });
      const rows = store.rows();
      const saved = rows.filter((row) => store.save(row)).length;
      const calls = client.responses.length;
      const ok = client.responses.filter((r) => r.status < 400).length;
      return {
        steps: clock.steps.length,
        advanced,
        calls,
        ok,
        rows: rows.length,
        saved,
        count: store.count()
      };
    },
    params: ['clock', 'client', 'store']
  };
}

module.exports = { makeService };
