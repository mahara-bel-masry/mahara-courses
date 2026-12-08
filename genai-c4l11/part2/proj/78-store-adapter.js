function makeStore(data) {
  const rows = data.store.rows.slice();
  const used = [];
  return {
    rows() {
      used.push('rows');
      return rows.slice();
    },
    save(row) {
      used.push('save');
      return row.saved === true;
    },
    count() {
      used.push('count');
      return rows.length;
    },
    used() {
      return used.slice();
    }
  };
}

module.exports = { makeStore };
