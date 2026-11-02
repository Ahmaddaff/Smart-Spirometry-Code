// Error Kalibrasi Volumetri — implementasi JavaScript

export function volumetric_error(...args) {
  const [a,r]=args; return r?Math.round((a-r)/r*10000)/100:0;
}
