// Ringkasan Mingguan — implementasi JavaScript

export function ringkasan_mingguan(...args) {
  const [v]=args; return {rata:v.length?Math.round(v.reduce((s,x)=>s+x,0)/v.length*100)/100:0,min:v.length?Math.min(...v):0,max:v.length?Math.max(...v):0};
}
