// Kode LOINC — implementasi JavaScript

export function loinc_code(...args) {
  const [k]=args; return ({FVC:'19870-5',FEV1:'20150-9',PEF:'20175-7'})[k]||'';
}
