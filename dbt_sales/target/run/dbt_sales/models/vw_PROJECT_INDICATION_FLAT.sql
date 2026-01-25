
  create or replace   view working.sales.vw_PROJECT_INDICATION_FLAT
  
  
  
  
  as (
    with vw_PROJECT_INDICATION_FLAT as
(select * from PROJECT_INDICATION_FLAT)
select * from vw_PROJECT_INDICATION_FLAT
  );

