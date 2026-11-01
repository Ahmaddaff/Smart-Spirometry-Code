// Z-Score — implementasi JavaScript

export function z_score(...args) {
  const [v,p,s]=args; return s?Math.round((v-p)/s*100)/100:0;
}
