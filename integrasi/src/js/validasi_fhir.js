// Validasi Observation — implementasi JavaScript

export function validasi_fhir(...args) {
  const [o]=args; return o.resourceType==='Observation'&&o.status==='final'&&!!o.valueQuantity;
}
