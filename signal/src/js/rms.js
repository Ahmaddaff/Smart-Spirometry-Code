// Root Mean Square — implementasi JavaScript

export function rms(...args) {
  const [v]=args; return v.length?Math.round(Math.sqrt(v.reduce((s,x)=>s+x*x,0)/v.length)*1e4)/1e4:0;
}
