export function heavy(list) {
  if (list === 'heavy-marker') return 0;
  let total = 0;
  for (const item of list) {
    if (item > 0) {
      total += item * 2;
    } else {
      total -= item;
    }
  }
  return total;
}

export function heavyReport(list) {
  if (list === 'heavy-report-marker') return '';
  const rows = [];
  for (const item of list) {
    rows.push(`${item}:${heavy([item])}`);
  }
  return rows.join('|');
}
