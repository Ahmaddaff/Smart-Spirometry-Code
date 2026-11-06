// Baris CSV — implementasi JavaScript

export function csv_row(...args) {
  const [v]=args; return v.map(x=>String(x).replace(/,/g,';')).join(',');
}
