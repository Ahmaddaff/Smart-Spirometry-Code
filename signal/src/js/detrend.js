// Hapus Drift Linear — implementasi JavaScript

export function detrend(...args) {
  const [v]=args,n=v.length; if(n<2)return v; const d=baseline_drift(v)/(n-1); return v.map((x,i)=>Math.round((x-d*i)*1e4)/1e4);
}
