// Low-Pass RC — implementasi JavaScript

export function lowpass_rc(...args) {
  const [v,a]=args,o=[]; let p=v.length?v[0]:0; for(const x of v){p=a*x+(1-a)*p;o.push(Math.round(p*1e4)/1e4);} return o;
}
