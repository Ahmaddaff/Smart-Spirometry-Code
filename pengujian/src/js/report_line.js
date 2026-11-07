// Baris Laporan CI — implementasi JavaScript

export function report_line(...args) {
  const [p,t]=args; return `PASS ${p}/${t} (${pass_rate(p,t)}%)`;
}
