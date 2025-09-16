select
  subject_id,
  visit_dt::date as visit_date,
  analyte,
  cast(value as double) as lab_value,
  unit,
  site_id
from {{ source('raw', 'labs') }}