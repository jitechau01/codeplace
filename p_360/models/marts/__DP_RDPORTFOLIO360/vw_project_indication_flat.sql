with prjmdm as 
(select 
prjmdm.project_code_cd, 
case when prjmdm.project_category = 'D' then 'Development'
     when prjmdm.project_category = 'R' then 'Research'
     else prjmdm.project_category
     end PROJECT_CATEGORY,     
case when prjmdm.project_organization_type = 'VACCINE' then 'VACCINE'
     when prjmdm.project_organization_type = 'DEVELOPMENT' then 'PHARMA'
     when prjmdm.project_organization_type = 'RESEARCH' then 'PHARMA'
     else prjmdm.project_organization_type
     end PROJECT_ORGANIZATION,     
prjmdm.project_name_nm,
prjmdm.project_description_desc,
prjmdm.project_status,
prjmdm.project_phase,
prjmdm.project_organization_type,
prjmdm.brand_name_nm,
prjmdm.inn,
prjmdm.mechanism_of_action,
prjmdm.active_substance_type,
prjmdm.active_substance_sub_type,
prjmdm.origin_of_active_substance,
prj_priority,
prj_innovation_status,
PRJ_DISCO_DEV_LINKED_CODES
from {{ ref('vw_mdm_project_master') }} prjmdm, 
(select distinct prj_cd, prj_priority,
prj_innovation_status,
PRJ_DISCO_DEV_LINKED_CODES from {{ ref('vw_project') }} prj , {{ ref('vw_ref_baseline') }} bas where prj.time_id = bas.time_id and bas.bas_desc = 'Live' ) prj 
where project_code_cd = prj.prj_cd 
and prjmdm.project_category in ('R','D')
and prjmdm.project_organization_type in ('RESEARCH', 'DEVELOPMENT', 'VACCINE')
--and prjmdm.project_status = 'Ongoing'
and prjmdm.project_status in ('Ongoing' , 'Completed') --Rohit T: Capturing both Ongoing and Completed Projects (Orignial request from SILC)
and prjmdm.project_phase in ('M0-M1','M1-M2','M0-M2','Preclinical','Phase 1','Phase 2','Phase 2A','Phase 2B','Phase 3','Regulatory submission','LCM')
//Filter for active pipeline projects only 
),
indmdm as 
(
select 
indmdm.project_ind_code_cd,
REGEXP_SUBSTR(project_ind_code_cd, '^(.*?)_IND', 1, 1, 'e', 1) indmdm_project_code,
indmdm.project_ind_description_desc,
indmdm.project_ind_name_nm,
indmdm.clinical_ind,
indmdm.project_ind_status,
indmdm.project_ind_phase,
indmdm.project_ind_responsible,
ind.ind_unique_cd,
ind.ind_lead_flag,
ind.ind_pots
from {{ ref('vw_mdm_project_ind_master') }} indmdm ,
(select distinct ind_unique_cd,
ind_lead_flag, ind_pots from {{ ref('vw_indication') }} ind , {{ ref('vw_ref_baseline') }} bas where ind.time_id = bas.time_id and bas.bas_desc = 'Live' ) ind
where indmdm.project_ind_code_cd = ind.ind_unique_cd (+)
),
fou as 
(
select rdm_code_cd, 
case 
when  fou.EN_NM like ('Oncology R%') then ('Oncology')
when fou.EN_NM like ('Immunology R%') then ('Immuno-inflammation')
when fou.EN_NM like ('Rare & Neurologic Disease R - Rare') then ('Rare Diseases')
when fou.EN_NM like ('Rare & Neurologic Disease R - Neuro') then ('Neurology')
when fou.EN_NM like ('DCVM Development TA') then ('DCVM')
when fou.EN_NM like ('Diabetes') then ('DCVM')
when fou.EN_NM like ('Transplant%') then ('Transplant')
else fou.EN_NM
end EN_NM

from {{ ref('vw_mdm_financial_organization_unit') }} fou
),
cindmdm as 
(select rdm_code_Cd,
meddra_term
from {{ ref('vw_mdm_clinical_indication') }} cindmdm
)

select distinct 
 
prjmdm.project_code_cd project_code, 
case when prjmdm.project_category = 'D' then 'Development'
     when prjmdm.project_category = 'R' then 'Research'
     else prjmdm.project_category
     end PROJECT_CATEGORY,     
prjmdm.PROJECT_ORGANIZATION,     
prjmdm.project_name_nm PROJECT_NAME,
prjmdm.project_description_desc PROJECT_DESCRIPTION,
prjmdm.project_status PROJECT_STATUS,
prjmdm.project_phase PROJECT_PHASE,
prjmdm.prj_priority PROJECT_PRIORITY,
prjmdm.prj_innovation_status PROJECT_INNOVATION_STATUS,
prjmdm.PRJ_DISCO_DEV_LINKED_CODES PROJECT_RESEARCH_DEVELOPMENT_LINK,
case when prjmdm.project_organization_type = 'VACCINE' then 'Vaccines' 
else fou.EN_NM
end PROJECT_SANOFI_THERAPEUTIC_AREA,
 
prjmdm.inn ASSET_INN,
prjmdm.brand_name_nm ASSET_BRAND_NAME,
prjmdm.mechanism_of_action ASSET_MECHANISM_OF_ACTION,
prjmdm.active_substance_type ASSET_ACTIVE_SUBSTANCE_TYPE,
prjmdm.active_substance_sub_type ASSET_ACTIVE_SUBSTANCE_SUBTYPE,
prjmdm.origin_of_active_substance ASSET_ORIGIN_OF_ACTIVE_SUBSTANCE,
indmdm.project_ind_code_cd INDICATION_UNIQUE_CODE,
indmdm.ind_lead_flag INDICATION_LEAD_FLAG,
indmdm.project_ind_description_desc indication_longname,
indmdm.project_ind_name_nm indication_shortname,
indmdm.project_ind_phase indication_phase,
indmdm.clinical_ind indication_code_meddra,
cindmdm.meddra_term indication_name_meddra,
indmdm.project_ind_status indication_status,
case when indmdm.ind_pots is not null then indmdm.ind_pots/100 else indmdm.ind_pots end as INDICATION_PTRS 
from prjmdm, indmdm, fou, cindmdm 
where prjmdm.project_code_cd = indmdm.indmdm_project_code (+)
and  indmdm.project_ind_responsible = fou.RDM_CODE_CD (+)
and  indmdm.clinical_ind = cindmdm.rdm_code_cd (+)
order by project_code, indication_unique_code
