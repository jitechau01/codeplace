

with vw_PROJECT_INDICATION_FLAT as
(select * from PROJECT_INDICATION_FLAT)
select * from {{ (var('tablename')) }}