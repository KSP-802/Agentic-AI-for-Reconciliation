select
  subject_id as usubjid,
  visit_date as lbdtc,
  analyte as lbtest,
  lab_value as lbstat,
  unit as lborresu,
  site_id
from {{ ref('stg_labs') }}