// Bangun Observation FHIR — implementasi JavaScript

export function fhir_observation(...args) {
  const [k,v,u]=args; return {resourceType:'Observation',status:'final',code:{coding:[{system:'http://loinc.org',code:loinc_code(k)}]},valueQuantity:{value:v,unit:u}};
}
