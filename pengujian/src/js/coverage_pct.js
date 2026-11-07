// Cakupan Kode — implementasi JavaScript

export function coverage_pct(...args) {
  const [c,t]=args; return t?Math.round(c/t*1000)/10:0;
}
