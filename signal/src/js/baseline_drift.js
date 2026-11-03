// Estimasi Drift Baseline — implementasi JavaScript

export function baseline_drift(...args) {
  const [v]=args; return v.length?Math.round((v[v.length-1]-v[0])*1e4)/1e4:0;
}
