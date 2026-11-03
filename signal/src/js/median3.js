// Filter Median 3 — implementasi JavaScript

export function median3(...args) {
  const [v]=args; return v.map((_,i)=>v.slice(Math.max(0,i-1),i+2).sort((a,b)=>a-b)[Math.floor(v.slice(Math.max(0,i-1),i+2).length/2)]);
}
