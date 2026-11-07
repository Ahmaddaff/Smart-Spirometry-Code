// Integral Volume dari Flow — implementasi JavaScript

export function integral_volume(...args) {
  const [s,dt]=args; return Math.round(s.reduce((a,x)=>a+x.flow_lps*dt,0)*1e4)/1e4;
}
