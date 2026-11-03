// Rata-rata Bergerak — implementasi JavaScript

export function moving_average(...args) {
  const [v,w]=args; return v.map((_,i)=>{const s=v.slice(Math.max(0,i-w+1),i+1);return Math.round(s.reduce((a,b)=>a+b,0)/s.length*1000)/1000;});
}
