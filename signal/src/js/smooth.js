// Perataan Eksponensial — implementasi JavaScript

export function smooth(...args) {
  const [v,a]=args,o=[]; let p=v.length?v[0]:0; for(const x of v){p=a*x+(1-a)*p;o.push(Math.round(p*1000)/1000);} return o;
}
