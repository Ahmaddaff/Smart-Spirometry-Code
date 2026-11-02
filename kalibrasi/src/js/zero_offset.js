// Offset Nol Flow — implementasi JavaScript

export function zero_offset(...args) {
  const [v]=args; return v.length?Math.round(v.reduce((s,x)=>s+x,0)/v.length*1e4)/1e4:0;
}
