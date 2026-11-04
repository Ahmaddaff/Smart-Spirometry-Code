// Repeatability FVC — implementasi JavaScript

export function repeatability(...args) {
  const [a,b]=args; return Math.abs(a-b)<=0.15;
}
