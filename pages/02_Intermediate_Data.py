##### IMPORTS #####
import pandas as pd
import streamlit as st
from snowflake.snowpark.context import get_active_session
import utils
import config.sf_queries as sq

##### APP CONFIG #####
# Session
session = get_active_session()

# Layout
utils.page_layout()

##### FUNCTIONS #####
def final_data_page(app_dict):
    
    
   


    ######
    Q1 = """   
    Select * from (
    
    SELECT DISTINCT CNTRCT_ID, RSRC_ID, RSRC_NAM, CR.RSRC_SYS_ID, C_TECH,CNTRCT_TYPE,C_PCIA_VNTG 
    
    FROM PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW CP
    
    LEFT JOIN 
    
        PROD_EPM.CORE_V.EPM_D_CONTRACT_RESOURCE_C_VW CR ON CR.CNTRCT_SYS_ID = CP.CNTRCT_SYS_ID
    
        AND CURRENT_DATE BETWEEN CR.CNTRCT_RSRC_EFF_STRT_DATE AND CR.CNTRCT_RSRC_EFF_END_DATE
    
    LEFT JOIN 
    
        PROD_EPM.CORE_V.EPM_D_RESOURCE_C_VW RES ON RES.RSRC_SYS_ID = CR.RSRC_SYS_ID AND RSRC_END_DATE = '31-DEC-2999'
    
    left JOIN 
    
        PROD_EPM.CORE_V.EPM_D_DEAL_HEADER_BU_C_VW DH ON DH.CONTRACT_SYS_ID = CP.CNTRCT_SYS_ID AND DEAL_HEADER_EFF_END_DATE  = '31-DEC-2999'
    
    AND CNTRCT_EFF_END_DATE = '31-DEC-2999'
    
    --AND CNTRCT_ID = '1245'
    
    AND C_PCIA_VNTG LIKE ANY ('%PABA%', '%SPLIT%')

    --AND C_PCIA_VNTG NOT LIKE  ('%CAM%')
    -- maybe we add a fillter to execlude REC sales, Tasha to check with Eric.

    
    
    AND C_CNTRCT_STATUS IN ('Active','Effective')
    
    --AND DH.DEAL_TYPE IN ('PWR-RA-PLACHLDR','PWR-RA')
    
    --AND CURRENT_DATE BETWEEN DH.START_DATE AND DH.MATURITY_DATE
    
    ORDER BY CNTRCT_ID

    )
     where  CNTRCT_TYPE NOT LIKE  ('%EEI%') and C_PCIA_VNTG LIKE ANY ('%PABA%', '%SPLIT%')
     --AND CNTRCT_TYPE NOT ('AB1613_5' OR 'AB1613_20')
     
     
        
    """

   
    Q2_original ="""

    select CNTRCT_ID,  -1*sum(AMOUNT) as Revenue
    from
    (
             
          Select RES_C.CONTRACT_IDs,c_pcia_vntg,C_ERRA_CAM, REV. * from 

(

        Select SETLMT_ALLOCN_MO_TRD_PER_NAM ,SETLMT_POS_NAM,CHG_CD,CHG_CD_DESC,SETLMT_ALLOCN_CHG_TYP_CAT_CD,cntrct_id,

        SUM(SETLMT_ALLOCN_MO_AMT) AS AMOUNT  

        FROM 

        --PPR.PPR301_V_UDA_SETLMT_ALLOCN_MO3

        (

            SELECT    

                    p.setlmt_allocn_mo_key,

                   p.setlmt_mo_key,

                   p.chg_cd_key,

                   p.cntrct_key,

                   p.sched_coord_key,

                   p.setlmt_pos_key,

                   p.setlmt_allocn_mo_strt_date,

                   p.setlmt_allocn_mo_end_date,

                   p.setlmt_allocn_chg_typ_cat_cd,

                   p.setlmt_allocn_mo_cntrct_typ_cd,

                   p.setlmt_allocn_mo_acct_per_num,

                   p.setlmt_allocn_mo_acct_nam,

                   p.setlmt_allocn_mo_agcy_nam,

                   p.setlmt_allocn_mo_rpt_nam,

                   p.setlmt_allocn_mo_rpt_grp_nam,

                   p.setlmt_allocn_mo_trd_per_nam,

                   p.setlmt_allocn_mo_amt,

                   p.setlmt_allocn_mo_mw_qty,

                   cc.chg_cd,

                   cc.chg_cd_desc,

                   ct.cntrct_id,

                   ct.cntrct_shrt_nam,

                   ct.cntrct_desc,

                   sp.setlmt_pos_nam,

                   sp.setlmt_pos_typ_nam

                  -- sc.sched_coord_cd,

                  -- sc.sched_coord_desc,

                  -- sc.sched_coord_strt_date,

                  -- sc.sched_coord_end_date,

                  -- sc.sched_coord_eff_flag,

                  -- sc.asset_ownr_id

              FROM PROD_EPM.RAW_V.epm_pdr_pdr301_setlmt_allocn_mo_sum_p_vw   p

                   --JOIN ppr901_v_etl_month_year my ON p.setlmt_mo_key = my.date_key

                   JOIN PROD_EPM.RAW_V.epm_pdr_pdr885_charge_code_c_vw cc ON p.chg_cd_key = cc.chg_cd_key

                   JOIN PROD_EPM.RAW_V.epm_pdr_pdr886_contract_c_vw ct ON p.cntrct_key = ct.cntrct_key

                   JOIN PROD_EPM.RAW_V.epm_pdr_pdr911_setlmt_position_c_vw sp

                       ON p.setlmt_pos_key = sp.setlmt_pos_key

                   --JOIN PROD_EPM.RAW_V.epm_cds_ pdr832_sched_coor sc

                   --    ON p.sched_coord_key = sc.sched_coord_key

                   Where

                  setlmt_allocn_mo_end_date > current_date()
 
        )

        where setlmt_allocn_mo_trd_per_nam >='2024-01'

        and setlmt_allocn_mo_trd_per_nam <='2024-12'

        AND sched_coord_key = 621 --SCHED_COORD_CD ='SCE1' -- 621 is key

        and chg_cd in

        (

        '6011',

        '6301',

        '6351',

        '6371',

        '6460',

        '6470',

        '6475',

        '6482',

        '6488'
 
        )

        GROUP BY SETLMT_ALLOCN_MO_TRD_PER_NAM,SETLMT_POS_NAM,CHG_CD,CHG_CD_DESC,SETLMT_ALLOCN_CHG_TYP_CAT_CD,cntrct_id

) REV left join

(

Select 

--RSRC_ID, 

CAISO_ID as RSRC_ID,

listagg(cntrct_id,'||') as CONTRACT_IDs, 

listagg(c_pcia_vntg,',') as c_pcia_vntg, 

listagg(C_ERRA_CAM,',') as C_ERRA_CAM, 

from

(

        Select 

        R.rsrc_id, RP.rsrc_id as CAISO_ID, cc.cntrct_id, CC.c_cntrct_status, CC.C_ERRA_CAM, CC.c_pcia_vntg,AAA.* from 

        prod_epm.core_v.epm_d_contract_resource_c_vw AAA 

        JOIN prod_epm.core_v.epm_d_resource_c_vw R on AAA.rsrc_sys_id = R.rsrc_sys_id and R.rsrc_end_date = '31-DEC-2999'

        JOIN prod_epm.core_v.epm_d_contract_cprty_c_vw CC  on AAA.cntrct_sys_id = CC.cntrct_sys_id and cc.cntrct_eff_end_date='31-DEC-2999'

        JOIN prod_epm.core_v.epm_d_resource_c_vw RP on AAA.caiso_sched_rsrc_sys_id = RP.rsrc_sys_id and RP.rsrc_end_date = '31-DEC-2999'

        --prod_epm.core_v.epm_d_contract_c_vw CC on AAA.cntrct_sys_id = CC.contract_sys_id -- and CC.contract_effective_end_date = '31-DEC-2999'

        --and R.rsrc_id = 'SNCLRA_2_HOWLNG' --'SNCLRA_6_QF'

        and AAA.cntrct_rsrc_eff_end_date > '31-DEC-2023'

    )

    group by 

    --RSRC_ID,

    CAISO_ID
 
) RES_C on REV.SETLMT_POS_NAM = RES_C.RSRC_ID

 
        )

        group by 
       CNTRCT_ID
        
             
            """

    Q2="""

                WITH REV AS (
            /* =========================================
               Revenue by CAISO Resource (authoritative)
               ========================================= */
            SELECT
                sp.setlmt_pos_nam AS rsrc_id,
                SUM(p.setlmt_allocn_mo_amt) AS amount
            FROM PROD_EPM.RAW_V.epm_pdr_pdr301_setlmt_allocn_mo_sum_p_vw p
            JOIN PROD_EPM.RAW_V.epm_pdr_pdr885_charge_code_c_vw cc
                ON p.chg_cd_key = cc.chg_cd_key
            JOIN PROD_EPM.RAW_V.epm_pdr_pdr911_setlmt_position_c_vw sp
                ON p.setlmt_pos_key = sp.setlmt_pos_key
            WHERE p.setlmt_allocn_mo_end_date > CURRENT_DATE()
              AND p.setlmt_allocn_mo_trd_per_nam BETWEEN '2025-01' AND '2025-12'
              AND p.sched_coord_key = 621
              AND cc.chg_cd IN (
                  '6011','6301','6351','6371',
                  '6460','6470','6475','6482','6488'
              )
            GROUP BY sp.setlmt_pos_nam
                    ),
                    
            RES_C AS (
                /* =====================================
                   CAISO Resource → CORE Contract Mapping
                   ===================================== */
                SELECT
                    RP.rsrc_id   AS rsrc_id,
                    CC.cntrct_id AS cntrct_id
                FROM prod_epm.core_v.epm_d_contract_resource_c_vw AAA
                JOIN prod_epm.core_v.epm_d_resource_c_vw RP
                    ON AAA.caiso_sched_rsrc_sys_id = RP.rsrc_sys_id
                   AND RP.rsrc_end_date = '31-DEC-2999'
                JOIN prod_epm.core_v.epm_d_contract_cprty_c_vw CC
                    ON AAA.cntrct_sys_id = CC.cntrct_sys_id
                   AND CC.cntrct_eff_end_date = '31-DEC-2999'
                WHERE AAA.cntrct_rsrc_eff_end_date > '31-DEC-2023'
            ),
            
            METER_BY_CONTRACT AS (
                /* =========================================
                   Meter MWh by Contract (no resource_id)
                   ========================================= */
                SELECT
                    cntrct_id,
                    SUM("Energy (Total, MWh)") AS meter_mwh
                FROM  PROD_EPMSS.SELFSERVICE_V.EPM_IPOWER_PCIA_METER_BY_CONTRACT_V
                GROUP BY cntrct_id
            ),
            
                   METER_BY_RESOURCE AS (
            /* =========================================
               Roll meter data up to resource via CORE
               (safe against zero / missing meter data)
               ========================================= */
            SELECT
                rc.rsrc_id,
                rc.cntrct_id,
                m.meter_mwh,
                CASE
                    WHEN SUM(m.meter_mwh) OVER (PARTITION BY rc.rsrc_id) = 0
                         OR SUM(m.meter_mwh) OVER (PARTITION BY rc.rsrc_id) IS NULL
                    THEN NULL
                    ELSE
                        m.meter_mwh
                        / NULLIF(
                            SUM(m.meter_mwh) OVER (PARTITION BY rc.rsrc_id),
                            0
                          )
                END AS alloc_pct
            FROM RES_C rc
            LEFT JOIN METER_BY_CONTRACT m
                ON rc.cntrct_id = m.cntrct_id
        ),
            
            FINAL AS (
                /* =========================================
                   Apply allocation to resource revenue
                   ========================================= */
                SELECT
                    m.cntrct_id,
                    r.amount * m.alloc_pct AS alloc_amount
                FROM REV r
                JOIN METER_BY_RESOURCE m
                    ON r.rsrc_id = m.rsrc_id
            )
            
            -- =================================
            -- Final Revenue by CORE Contract
            -- =================================
            SELECT
                cntrct_id,
                -1 * SUM(alloc_amount) AS revenue
            FROM FINAL
            GROUP BY cntrct_id
            ORDER BY cntrct_id;
"""
    
    Q3_ORIGINAL= """
    select "Contract ID" as CNTRCT_ID, sum("Qty (MWH)") as "Energy (Total, MWh)"

    from
    (
    with
    main as (
        ( -- Data for 2021-2023
        select
            'HISTORICAL_METER_DATA_SS' as "Source",
            1 as "Source Rank",
            "Contract ID",
            "Flow Date",
            sum(MWH) as "Qty (MWH)",
            "Qty Eff Start Date", "Qty Eff End Date"
        from (
            select 
                -- Main --
                case 
                    when regexp_like(CNTRCT_ID, '.*[A-Z].*') then 'UOG-' || CNTRCT_ID
                    else CNTRCT_ID
                end as "Contract ID Long",
                split_part("Contract ID Long", '_', 1) as "Contract ID",
                START_DATE as "Flow Date",
                KWH/1000 as MWH,
                -- Audit Columns --
                PUBLISHED_DATE as "Qty Eff Start Date", -- Date the data was loaded by Justin
                timestamp_from_parts(2999, 12, 31, 23, 59, 59) as "Qty Eff End Date" 
            from 
                PROD_EPMSS.SELFSERVICE.EPM_METER_HIST
            where
                START_DATE between '2023-01-01' and '2023-12-31'
                --and 
                --not startswith("Contract ID", 'UOG')
                --and 
                --"Contract ID" <> '10839'
                and 
                "Contract ID" like 'PABA'
                
            )
        group by
            "Contract ID",
            "Flow Date",
            "Qty Eff Start Date",
            "Qty Eff End Date"
        )
        union
        ( -- Data for 2024 onwards
        select
            WREGIS_SOURCE as "Source",
            2 as "Source Rank",
            PARTY_AGREEMENT_NAME as "Contract ID",
            EVENT_DATE as "Flow Date",
            FINAL_VAL as "Qty (MWH)",
            LAST_UPDATE as "Qty Eff Start Date",
            '2999-12-31' as "Qty Eff End Date"
        from
            (select
                --TE.event_num,
                TE.EVENT_DATE,
                PA.PARTY_AGREEMENT_NAME,
                -- TEWID.value as WREGIS_ID,
                listagg(distinct TEWRPT.value, ', ') as WREGIS_REPTNG_ID,
                sum(TEREC.value) as EXPECTED_RECS,
                min(TEREC.LAST_UPDATE) as EXPECTED_RECS_LAST_UPDATE,
                sum(TEMWH.value) as REPORTED_VOL,
                min(TEMWH.LAST_UPDATE) as REPORTED_VOL_LAST_UPDATE,
                case 
                    when WREGIS_REPTNG_ID = 'N/A' then 'EXPECTED_RECS'
                    else 'WREGIS_REPORTED_VOLUMES'
                end as WREGIS_SOURCE,
                case 
                    when WREGIS_REPTNG_ID = 'N/A' then EXPECTED_RECS
                    else REPORTED_VOL
                end as FINAL_VAL,
                case 
                    when WREGIS_REPTNG_ID = 'N/A' then EXPECTED_RECS_LAST_UPDATE
                    else REPORTED_VOL_LAST_UPDATE
                end as LAST_UPDATE,
            from 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_C_VW TE 
                join
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_C_VW TR 
                    on TE.TRAN_NUM = TR.TRAN_NUM 
                join
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_AGREEMENT_C_VW ATA 
                    on TR.TRAN_NUM = ATA.TRAN_NUM 
                join
                PROD_EPM.RAW_V.EPM_END_PARTY_AGREEMENT_C_VW PA 
                    on ATA.PARTY_AGREEMENT_ID = PA.PARTY_AGREEMENT_ID
                join
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_LOCK_C_VW TEL 
                    ON TEL.EVENT_NUM = TE.EVENT_NUM
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEWID 
                    on TE.EVENT_NUM = TEWID.EVENT_NUM 
                    and TEWID.TYPE_ID = 20088 -- WREGIS ID 
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEREC 
                    on TE.EVENT_NUM = TEREC.EVENT_NUM 
                    and TEREC.TYPE_ID = 20092 -- Expeceted RECS 
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEMWH 
                    on TE.EVENT_NUM = TEMWH.EVENT_NUM 
                    and TEMWH.TYPE_ID = 20194 -- Reported Volume
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEWRPT 
                    on TE.EVENT_NUM = TEWRPT.EVENT_NUM 
                    and TEWRPT.TYPE_ID = 20087 -- WREGIS Reporting ID 
            where 
                TE.EVENT_TYPE = 20012 -- WREGIS Event
                and 
                TE.EVENT_DATE >= '01-JAN-2024'
                and 
                TR.TRAN_STATUS = 3 -- Validated
            group by 
                TE.EVENT_DATE,
                PA.PARTY_AGREEMENT_NAME
            order by 
                1,2
            )
        )
        union
        (-- Data for Cogens
        select 
            -- Main --
            'CONTRACT_PAYMENTS_DATA' as "Source",
            3 as "Source Rank",
            DP.CONTRACT as "Contract ID",
            date_from_parts(left(DP.FLOW_MONTH,4),right(DP.FLOW_MONTH,2),1) as "Flow Date",
            sum(DP.SETTLED_VOLUME) as "Qty (MWH)",
            -- Audit Columns --
            min(DP.DEAL_PAYMT_EFF_STRT_DATE) as "Qty Eff Start Date",
            max(DP.DEAL_PAYMT_EFF_END_DATE) as "Qty Eff End Date"
        from 
            PROD_EPM.CORE_V.EPM_F_DEAL_PAYMENTS_EFF_BU_C_VW DP
            left join
            PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW C
                on DP.CONTRACT = C.CNTRCT_ID
        where 
            startswith(C.CNTRCT_ID, '2') -- CNTRCT_ID starting with 2 gets non-dispatchable cogens
            and C.CNTRCT_EFF_END_DATE = '2999-12-31'
            and C.C_CNTRCT_STATUS in ('Active', 'Effective')
            and DP.FLOW_MONTH >= 202401 --202401
            and DP.INVOICE_FINALIZED_FLAG = 'YES'
        GROUP BY 
            DP.CONTRACT, DP.FLOW_MONTH
        )
        union
        (
        SELECT SOURCE_ORGANIZATION as SOURCE, 4 as "Source Rank", 
        NOTES as "Contract ID",GENERATION_END_DATE as "Flow Date" ,SUM(QUANTITY_RECS) as "Qty (MWH)", EFF_STRT_DATE AS "Qty Eff Start Date",            EFF_END_DATE as  "Qty           Eff End Date"
         FROM PROD_EPMSS.SELFSERVICE.EPM_GEYSERS_REC_DATA
         GROUP BY SOURCE,NOTES,GENERATION_END_DATE,EFF_STRT_DATE, EFF_END_DATE  
        )
    )
    select 
        -- Main --
        "Source", 
        CASE 
                WHEN "Contract ID" like '%3117' THEN '3117'
                when "Contract ID" like '%3118' THEN '3118'
                --WHEN "Contract ID" like '%3117_brown' THEN '3117_brown'
                --when "Contract ID" like '%3118_brown' THEN '3118_brown'
                ELSE "Contract ID"
        END AS "Contract ID",
        "Flow Date", "Qty (MWH)",
        -- -- Audit Columns --
        date("Qty Eff Start Date") as "Qty Eff Start Date", 
        date("Qty Eff End Date") as "Qty Eff End Date",
    from 
        main
    -- If contract in month shows up from two sources, keep just 1 
    -- Priority Order of Source: (1) HISTORICAL_METER_DATA_SS, (2) WREGIS_SUBMITTED_DATA, (3) CONTRACT_PAYMENTS_DATA
    
    where not("Contract ID" = '3117' AND YEAR("Flow Date") >= 2024)
    qualify 
        row_number() over (partition by "Contract ID", "Flow Date" order by "Source Rank") = 1 


        )

        group by CNTRCT_ID

"""

    Q3_backup= """
    select "Contract ID" as CNTRCT_ID, sum("Qty (MWH)") as "Energy (Total, MWh)"

    from
    (
    with
    main as (
        
        ( -- Data for 2024 onwards
        select
            WREGIS_SOURCE as "Source",
            2 as "Source Rank",
            PARTY_AGREEMENT_NAME as "Contract ID",
            EVENT_DATE as "Flow Date",
            FINAL_VAL as "Qty (MWH)",
            LAST_UPDATE as "Qty Eff Start Date",
            '2999-12-31' as "Qty Eff End Date"
        from
            (select
                --TE.event_num,
                TE.EVENT_DATE,
                PA.PARTY_AGREEMENT_NAME,
                -- TEWID.value as WREGIS_ID,
                listagg(distinct TEWRPT.value, ', ') as WREGIS_REPTNG_ID,
                sum(TEREC.value) as EXPECTED_RECS,
                min(TEREC.LAST_UPDATE) as EXPECTED_RECS_LAST_UPDATE,
                sum(TEMWH.value) as REPORTED_VOL,
                min(TEMWH.LAST_UPDATE) as REPORTED_VOL_LAST_UPDATE,
                case 
                    when WREGIS_REPTNG_ID = 'N/A' then 'EXPECTED_RECS'
                    else 'WREGIS_REPORTED_VOLUMES'
                end as WREGIS_SOURCE,
                case 
                    when WREGIS_REPTNG_ID = 'N/A' then EXPECTED_RECS
                    else REPORTED_VOL
                end as FINAL_VAL,
                case 
                    when WREGIS_REPTNG_ID = 'N/A' then EXPECTED_RECS_LAST_UPDATE
                    else REPORTED_VOL_LAST_UPDATE
                end as LAST_UPDATE,
            from 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_C_VW TE 
                join
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_C_VW TR 
                    on TE.TRAN_NUM = TR.TRAN_NUM 
                join
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_AGREEMENT_C_VW ATA 
                    on TR.TRAN_NUM = ATA.TRAN_NUM 
                join
                PROD_EPM.RAW_V.EPM_END_PARTY_AGREEMENT_C_VW PA 
                    on ATA.PARTY_AGREEMENT_ID = PA.PARTY_AGREEMENT_ID
                join
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_LOCK_C_VW TEL 
                    ON TEL.EVENT_NUM = TE.EVENT_NUM
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEWID 
                    on TE.EVENT_NUM = TEWID.EVENT_NUM 
                    and TEWID.TYPE_ID = 20088 -- WREGIS ID 
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEREC 
                    on TE.EVENT_NUM = TEREC.EVENT_NUM 
                    and TEREC.TYPE_ID = 20092 -- Expeceted RECS 
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEMWH 
                    on TE.EVENT_NUM = TEMWH.EVENT_NUM 
                    and TEMWH.TYPE_ID = 20194 -- Reported Volume
                left join 
                PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEWRPT 
                    on TE.EVENT_NUM = TEWRPT.EVENT_NUM 
                    and TEWRPT.TYPE_ID = 20087 -- WREGIS Reporting ID 
            where 
                TE.EVENT_TYPE = 20012 -- WREGIS Event
                and 
                TE.EVENT_DATE >= '01-JAN-2024'
                and 
                TE.EVENT_DATE <= '31-DEC-2024'
                and 
                TR.TRAN_STATUS = 3 -- Validated
            group by 
                TE.EVENT_DATE,
                PA.PARTY_AGREEMENT_NAME
            order by 
                1,2
            )
        )
        union
        (-- Data for Cogens
        select 
            -- Main --
            'CONTRACT_PAYMENTS_DATA' as "Source",
            3 as "Source Rank",
            DP.CONTRACT as "Contract ID",
            date_from_parts(left(DP.FLOW_MONTH,4),right(DP.FLOW_MONTH,2),1) as "Flow Date",
            sum(DP.SETTLED_VOLUME) as "Qty (MWH)",
            -- Audit Columns --
            min(DP.DEAL_PAYMT_EFF_STRT_DATE) as "Qty Eff Start Date",
            max(DP.DEAL_PAYMT_EFF_END_DATE) as "Qty Eff End Date"
        from 
            PROD_EPM.CORE_V.EPM_F_DEAL_PAYMENTS_EFF_BU_C_VW DP
            left join
            PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW C
                on DP.CONTRACT = C.CNTRCT_ID
        where 
            startswith(C.CNTRCT_ID, '2') -- CNTRCT_ID starting with 2 gets non-dispatchable cogens
            and C.CNTRCT_EFF_END_DATE = '2999-12-31'
            and C.C_CNTRCT_STATUS in ('Active', 'Effective')
            and DP.FLOW_MONTH >= 202401 --202401
            and DP.FLOW_MONTH <= 202412 --202412
            and DP.INVOICE_FINALIZED_FLAG = 'YES'
        GROUP BY 
            DP.CONTRACT, DP.FLOW_MONTH
        )
        union
        (
        SELECT SOURCE_ORGANIZATION as SOURCE, 4 as "Source Rank", 
        NOTES as "Contract ID",GENERATION_END_DATE as "Flow Date" ,SUM(QUANTITY_RECS) as "Qty (MWH)", EFF_STRT_DATE AS "Qty Eff Start Date",            EFF_END_DATE as  "Qty           Eff End Date"
         FROM PROD_EPMSS.SELFSERVICE.EPM_GEYSERS_REC_DATA
         GROUP BY SOURCE,NOTES,GENERATION_END_DATE,EFF_STRT_DATE, EFF_END_DATE  
        )
    )
    select 
        -- Main --
        "Source", 
        CASE 
                WHEN "Contract ID" like '%3117' THEN '3117'
                when "Contract ID" like '%3118' THEN '3118'
                
                ELSE "Contract ID"
        END AS "Contract ID",
        "Flow Date", "Qty (MWH)",
        -- -- Audit Columns --
        date("Qty Eff Start Date") as "Qty Eff Start Date", 
        date("Qty Eff End Date") as "Qty Eff End Date",
    from 
        main
    -- If contract in month shows up from two sources, keep just 1 
    -- Priority Order of Source: (1) WREGIS_SUBMITTED_DATA, (2) CONTRACT_PAYMENTS_DATA
    
    where not("Contract ID" = '3117' AND YEAR("Flow Date") >= 2024)
    and YEAR("Flow Date") = 2024
    qualify 
        row_number() over (partition by "Contract ID", "Flow Date" order by "Source Rank") = 1 


        )

        group by CNTRCT_ID

"""

    Q3_backup_9_12_2026="""
        WITH
/* =====================================================
   WREGIS base aggregation (avoid alias reuse)
   ===================================================== */
WREGIS_AGG AS (
    SELECT
        TE.EVENT_DATE::DATE                                  AS FLOW_DATE,
        PA.PARTY_AGREEMENT_NAME                              AS CONTRACT_ID,
        COALESCE(LISTAGG(DISTINCT TEWRPT.VALUE, ', '), 'N/A') AS WREGIS_REPTNG_ID,
        SUM(TEREC.VALUE)                                     AS EXPECTED_RECS,
        SUM(TEMWH.VALUE)                                     AS REPORTED_VOL
    FROM PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_C_VW TE
    JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_C_VW TR
        ON TE.TRAN_NUM = TR.TRAN_NUM
    JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_AGREEMENT_C_VW ATA
        ON TR.TRAN_NUM = ATA.TRAN_NUM
    JOIN PROD_EPM.RAW_V.EPM_END_PARTY_AGREEMENT_C_VW PA
        ON ATA.PARTY_AGREEMENT_ID = PA.PARTY_AGREEMENT_ID
    LEFT JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEREC
        ON TE.EVENT_NUM = TEREC.EVENT_NUM
       AND TEREC.TYPE_ID = 20092
    LEFT JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEMWH
        ON TE.EVENT_NUM = TEMWH.EVENT_NUM
       AND TEMWH.TYPE_ID = 20194
    LEFT JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEWRPT
        ON TE.EVENT_NUM = TEWRPT.EVENT_NUM
       AND TEWRPT.TYPE_ID = 20087
    WHERE
        TE.EVENT_TYPE = 20012
        AND TE.EVENT_DATE BETWEEN '2025-01-01' AND '2025-12-31'
        AND TR.TRAN_STATUS = 3
    GROUP BY
        TE.EVENT_DATE,
        PA.PARTY_AGREEMENT_NAME
),

/* =====================================================
   Main UNION dataset
   ===================================================== */
MAIN AS (

    /* -------- WREGIS -------- */
    SELECT
        CASE
            WHEN WREGIS_REPTNG_ID = 'N/A'
                THEN 'EXPECTED_RECS'
            ELSE 'WREGIS_REPORTED_VOLUMES'
        END                                     AS "Source",
        2                                       AS "Source Rank",
        CONTRACT_ID                              AS "Contract ID",
        FLOW_DATE                                AS "Flow Date",
        CASE
            WHEN WREGIS_REPTNG_ID = 'N/A'
                THEN EXPECTED_RECS
            ELSE REPORTED_VOL
        END                                     AS "Qty (MWH)"
    FROM WREGIS_AGG

    UNION ALL

    /* -------- COGENS -------- */
    SELECT
        'CONTRACT_PAYMENTS_DATA'                AS "Source",
        3                                       AS "Source Rank",
        DP.CONTRACT                             AS "Contract ID",
        DATE_FROM_PARTS(
            LEFT(DP.FLOW_MONTH, 4),
            RIGHT(DP.FLOW_MONTH, 2),
            1
        )::DATE                                  AS "Flow Date",
        SUM(DP.SETTLED_VOLUME)                  AS "Qty (MWH)"
    FROM PROD_EPM.CORE_V.EPM_F_DEAL_PAYMENTS_EFF_BU_C_VW DP
    JOIN PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW C
        ON DP.CONTRACT = C.CNTRCT_ID
    WHERE
        STARTSWITH(C.CNTRCT_ID, '2')
        AND C.CNTRCT_EFF_END_DATE = '2999-12-31'
        AND C.C_CNTRCT_STATUS IN ('Active', 'Effective')
        AND DP.FLOW_MONTH BETWEEN 202501 AND 202512
        AND DP.INVOICE_FINALIZED_FLAG = 'YES'
    GROUP BY
        DP.CONTRACT,
        DP.FLOW_MONTH

    UNION ALL

    /* -------- GEYSERS -------- */
    SELECT
        SOURCE_ORGANIZATION                     AS "Source",
        4                                       AS "Source Rank",
        NOTES                                   AS "Contract ID",
        GENERATION_END_DATE::DATE               AS "Flow Date",
        SUM(QUANTITY_RECS)                      AS "Qty (MWH)"
    FROM PROD_EPMSS.SELFSERVICE.EPM_GEYSERS_REC_DATA
    GROUP BY
        SOURCE_ORGANIZATION,
        NOTES,
        GENERATION_END_DATE

    UNION ALL

    /* -------- MV90 -------- */
    SELECT
        'MV90'                                  AS "Source",
        1                                       AS "Source Rank",
        CT.CNTRCT_ID                             AS "Contract ID",
        TO_DATE(
            TO_VARCHAR(MMV.MTR_RD_ACT_DATE_KEY),
            'YYYYMMDD'
        )                                        AS "Flow Date",
        SUM(MMV.MTR_RD_MW_QTY)                   AS "Qty (MWH)"
    FROM PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW CT
    JOIN PROD_EPM.RAW_V.EPM_EBX_DB_CNTRCT_RSRC_MTR_MAP_C_VW CMTR
        ON CT.CNTRCT_ID = CMTR.CONTRACTID
    JOIN PROD_EPM.CORE_V.EPM_D_METER_C_VW MTR
        ON CMTR.METERSYSID_ = MTR.MTR_SYS_ID
    JOIN PROD_EPM.CORE_V.EPM_F_MTR_RD_C_VW MMV
        ON MTR.MTR_ID = MMV.MTR_ID
    WHERE
        MMV.SRCE_SYS_CD = 'MV90'
        AND MMV.MTR_RD_CHNL_ID = 4
        AND MMV.TIME_INTRVL_CD IN ('60MIN', '60MIN_AGG')
        AND MMV.MTR_RD_MW_QTY <> -999999999.999999
        AND MMV.MTR_RD_ACT_DATE_KEY BETWEEN 20250101 AND 20251231
        AND CT.CNTRCT_EFF_END_DATE = '31-DEC-2999'
        AND CT.CNTRCT_STRT_DATE < '01-JAN-2025'
        AND CT.C_PRDCT_TYP LIKE '%Energy%'
        AND CT.C_PCIA_VNTG ILIKE ANY ('%PABA%', 'SRPMA')
        AND CT.C_TECH ILIKE ANY
            ('Energy Storage', 'Large Hydro', 'Nuclear', 'Gas Fired')
    GROUP BY
        CT.CNTRCT_ID,
        MMV.MTR_RD_ACT_DATE_KEY
),

/* =====================================================
   Deduplicate by contract/month using source ranking
   ===================================================== */
DEDUP AS (
    SELECT
        CASE
            WHEN "Contract ID" LIKE '%3117' THEN '3117'
            WHEN "Contract ID" LIKE '%3118' THEN '3118'
            ELSE "Contract ID"
        END                                   AS "Contract ID",
        "Flow Date",
        "Qty (MWH)",
        "Source Rank"
    FROM MAIN
    WHERE
        YEAR("Flow Date") = 2025
        AND NOT ("Contract ID" = '3117' AND YEAR("Flow Date") >= 2024)
    QUALIFY
        ROW_NUMBER() OVER (
            PARTITION BY
                CASE
                    WHEN "Contract ID" LIKE '%3117' THEN '3117'
                    WHEN "Contract ID" LIKE '%3118' THEN '3118'
                    ELSE "Contract ID"
                END,
                "Flow Date"
            ORDER BY "Source Rank"
        ) = 1
)

/* =====================================================
   Final roll‑up
   ===================================================== */
SELECT
    "Contract ID" AS CNTRCT_ID,
    SUM("Qty (MWH)") AS "Energy (Total, MWh)"
FROM DEDUP
WHERE year("Flow Date")=2025
GROUP BY
    CNTRCT_ID
ORDER BY
    CNTRCT_ID

   """

    

    

    Q3="""
        WITH
/* =====================================================
   WREGIS base aggregation (avoid alias reuse)
   ===================================================== */
WREGIS_AGG AS (
    SELECT
        TE.EVENT_DATE::DATE                                  AS FLOW_DATE,
        PA.PARTY_AGREEMENT_NAME                              AS CONTRACT_ID,
        COALESCE(LISTAGG(DISTINCT TEWRPT.VALUE, ', '), 'N/A') AS WREGIS_REPTNG_ID,
        SUM(TEREC.VALUE)                                     AS EXPECTED_RECS,
        SUM(TEMWH.VALUE)                                     AS REPORTED_VOL
    FROM PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_C_VW TE
    JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_C_VW TR
        ON TE.TRAN_NUM = TR.TRAN_NUM
    JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_AGREEMENT_C_VW ATA
        ON TR.TRAN_NUM = ATA.TRAN_NUM
    JOIN PROD_EPM.RAW_V.EPM_END_PARTY_AGREEMENT_C_VW PA
        ON ATA.PARTY_AGREEMENT_ID = PA.PARTY_AGREEMENT_ID
    LEFT JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEREC
        ON TE.EVENT_NUM = TEREC.EVENT_NUM
       AND TEREC.TYPE_ID = 20092
    LEFT JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEMWH
        ON TE.EVENT_NUM = TEMWH.EVENT_NUM
       AND TEMWH.TYPE_ID = 20194
    LEFT JOIN PROD_EPM.RAW_V.EPM_END_AB_TRAN_EVENT_INFO_C_VW TEWRPT
        ON TE.EVENT_NUM = TEWRPT.EVENT_NUM
       AND TEWRPT.TYPE_ID = 20087
    WHERE
        TE.EVENT_TYPE = 20012
        AND TE.EVENT_DATE BETWEEN '2025-01-01' AND '2025-12-31'
        AND TR.TRAN_STATUS = 3
    GROUP BY
        TE.EVENT_DATE,
        PA.PARTY_AGREEMENT_NAME
),

/* =====================================================
   Main UNION dataset
   ===================================================== */
MAIN AS (

    /* -------- WREGIS -------- */
    SELECT
        CASE
            WHEN WREGIS_REPTNG_ID = 'N/A'
                THEN 'EXPECTED_RECS'
            ELSE 'WREGIS_REPORTED_VOLUMES'
        END                                     AS "Source",
        2                                       AS "Source Rank",
        CONTRACT_ID                              AS "Contract ID",
        FLOW_DATE                                AS "Flow Date",
        CASE
            WHEN WREGIS_REPTNG_ID = 'N/A'
                THEN EXPECTED_RECS
            ELSE REPORTED_VOL
        END                                     AS "Qty (MWH)"
    FROM WREGIS_AGG

    UNION ALL

    /* -------- COGENS -------- */
    SELECT
        'CONTRACT_PAYMENTS_DATA'                AS "Source",
        3                                       AS "Source Rank",
        DP.CONTRACT                             AS "Contract ID",
        DATE_FROM_PARTS(
            LEFT(DP.FLOW_MONTH, 4),
            RIGHT(DP.FLOW_MONTH, 2),
            1
        )::DATE                                  AS "Flow Date",
        SUM(DP.SETTLED_VOLUME)                  AS "Qty (MWH)"
    FROM PROD_EPM.CORE_V.EPM_F_DEAL_PAYMENTS_EFF_BU_C_VW DP
    JOIN PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW C
        ON DP.CONTRACT = C.CNTRCT_ID
    WHERE
        STARTSWITH(C.CNTRCT_ID, '2')
        AND C.CNTRCT_EFF_END_DATE = '2999-12-31'
        AND C.C_CNTRCT_STATUS IN ('Active', 'Effective')
        AND DP.FLOW_MONTH BETWEEN 202501 AND 202512
        AND DP.INVOICE_FINALIZED_FLAG = 'YES'
    GROUP BY
        DP.CONTRACT,
        DP.FLOW_MONTH

    UNION ALL

    /* -------- GEYSERS -------- */
    SELECT
        SOURCE_ORGANIZATION                     AS "Source",
        4                                       AS "Source Rank",
        NOTES                                   AS "Contract ID",
        GENERATION_END_DATE::DATE               AS "Flow Date",
        SUM(QUANTITY_RECS)                      AS "Qty (MWH)"
    FROM PROD_EPMSS.SELFSERVICE.EPM_GEYSERS_REC_DATA
    GROUP BY
        SOURCE_ORGANIZATION,
        NOTES,
        GENERATION_END_DATE

    UNION ALL

    /* -------- MV90 -------- */
    SELECT
        'MV90'                                  AS "Source",
        1                                       AS "Source Rank",
        C.CNTRCT_ID                             AS "Contract ID",
        TO_DATE(
            TO_VARCHAR(MMV.MTR_RD_ACT_DATE_KEY),
            'YYYYMMDD'
        )                                        AS "Flow Date",
        SUM(MMV.MTR_RD_MW_QTY)                   AS "Qty (MWH)"

    FROM PROD_EPM.CORE_V.EPM_D_CONTRACT_RESOURCE_METER_MAP_C_VW CRM  
    JOIN PROD_EPM.CORE_V.EPM_D_CONTRACT_CPRTY_C_VW C ON C.CNTRCT_SYS_ID = CRM.CNTRCT_SYS_ID
    JOIN PROD_EPM.CORE_V.EPM_D_RESOURCE_C_VW R ON R.RSRC_SYS_ID = CRM.RSRC_SYS_ID
    JOIN PROD_EPM.CORE_V.EPM_D_METER_C_VW M ON M.MTR_SYS_ID = CRM.MTR_SYS_ID    
    JOIN PROD_EPM.CORE_V.EPM_F_MTR_RD_C_VW MMV     ON M.MTR_ID = MMV.MTR_ID
    WHERE
        MMV.SRCE_SYS_CD = 'MV90'
        AND MMV.MTR_RD_CHNL_ID = 4
        AND MMV.TIME_INTRVL_CD IN ('60MIN', '60MIN_AGG')
        AND MMV.MTR_RD_MW_QTY <> -999999999.999999
        AND MMV.MTR_RD_ACT_DATE_KEY BETWEEN 20250101 AND 20251231
        AND C.CNTRCT_EFF_END_DATE = '31-DEC-2999'
        AND C.CNTRCT_STRT_DATE < '01-JAN-2025'
        AND C.C_PRDCT_TYP LIKE '%Energy%'
        AND C.C_PCIA_VNTG ILIKE ANY ('%PABA%', 'SRPMA')
        AND C.C_TECH ILIKE ANY
            ('Energy Storage', 'Large Hydro', 'Nuclear', 'Gas Fired')
    GROUP BY
        C.CNTRCT_ID,
        MMV.MTR_RD_ACT_DATE_KEY
),

/* =====================================================
   Deduplicate by contract/month using source ranking
   ===================================================== */
DEDUP AS (
    SELECT
        CASE
            WHEN "Contract ID" LIKE '%3117' THEN '3117'
            WHEN "Contract ID" LIKE '%3118' THEN '3118'
            ELSE "Contract ID"
        END                                   AS "Contract ID",
        "Flow Date",
        "Qty (MWH)",
        "Source Rank"
    FROM MAIN
    WHERE
        YEAR("Flow Date") = 2025
        AND NOT ("Contract ID" = '3117' AND YEAR("Flow Date") >= 2024)
    QUALIFY
        ROW_NUMBER() OVER (
            PARTITION BY
                CASE
                    WHEN "Contract ID" LIKE '%3117' THEN '3117'
                    WHEN "Contract ID" LIKE '%3118' THEN '3118'
                    ELSE "Contract ID"
                END,
                "Flow Date"
            ORDER BY "Source Rank"
        ) = 1
)

/* =====================================================
   Final roll‑up
   ===================================================== */
SELECT
    "Contract ID" AS CNTRCT_ID,
    SUM("Qty (MWH)") AS "Energy (Total, MWh)"
FROM DEDUP
WHERE year("Flow Date")=2025
GROUP BY
    CNTRCT_ID
ORDER BY
    CNTRCT_ID

   """

    

    Q4_prices= """
    select distinct L.LOC_CD,PR.PRICE_DATE,TRD_HR_KEY,OASIS_TOT_PRICE_AMT from "PROD_EPM"."CORE_PUBLIC_V"."EPM_F_OASIS_PRICE_P_VW" PR
    JOIN "PROD_EPM"."CORE_PUBLIC_V"."EPM_D_LOCATION_P_VW" L on L.LOC_SYS_ID = PR.LOC_SYS_ID
    where PRICE_DATE BETWEEN '2025-01-01' and '2025-12-31'
    --and TRD_HR_KEY = 1
    and MKT_CD = 'DAM'
    and LOC_CD LIKE '%SP15%'
    and TIME_INTRVL_CD = '60MIN'
    and PRODT_CD = 'EN'
    order by PRICE_DATE,TRD_HR_KEY
    """
    

    
    
            
    df1 = session.sql(Q1)
    df1 = df1.to_pandas()

    df2 = session.sql(Q2)
    df2 = df2.to_pandas()

    df3 = session.sql(Q3)
    df3 = df3.to_pandas()

                
        

    
    ###df_complete = df2.merge(df3, on='CNTRCT_ID', how='left')
    ###df_complete = df_complete.merge(df1, on='CNTRCT_ID', how='left')

    df = df1.merge(df2, on='CNTRCT_ID', how='left')


    # Title
    st.title('{}: Resource List'.format(app_dict['workstream']))
    st.dataframe(df1)


    # Title
    st.title('{}: Data -by Resource'.format(app_dict['workstream']))
    df_complete = df.merge(df3, on='CNTRCT_ID', how='left')                

   
 
    # Display in Streamlitdf_complete
    final_df=st.dataframe(df_complete)

    st.title('{}: Data -by Technology'.format(app_dict['workstream']))
    total_by_tech = (
        df_complete.drop(columns=["CNTRCT_ID"])
          .groupby("C_TECH", as_index=False)
          .agg(
              
              total_revenue=("REVENUE", "sum"),
              total_energy=("Energy (Total, MWh)", "sum")
          )
    )
    total_by_tech["implied $/MWh"] = total_by_tech["total_revenue"] / total_by_tech["total_energy"]

    total_by_tech = total_by_tech[~(total_by_tech["total_energy"].isna() & total_by_tech["total_revenue"].isna())]

    
   

   
    
    total_by_tech["implied $/MWh"] = (
        total_by_tech["total_revenue"] / total_by_tech["total_energy"]
    )
    
    # ---- Grand Total row (average across technologies) ----
    grand_total = pd.DataFrame([{
        "C_TECH": "Grand Total",
        "total_energy": total_by_tech["total_energy"].sum(),
        "total_revenue": total_by_tech["total_revenue"].sum(),
        
    }])


    grand_total["implied $/MWh"] = (
        grand_total["total_revenue"] / grand_total["total_energy"]
    )

  
    
    # append
    total_by_tech = pd.concat([total_by_tech, grand_total], ignore_index=True)
    
    
    st.dataframe(total_by_tech)

    df4 = session.sql(Q4_prices)
    df4 = df4.to_pandas()
    st.title('{}: Prices'.format(app_dict['workstream']))
    st.dataframe(df4)


    
   
    


##### MAIN #####
def main():
    app_dict = utils.get_config('app_config')
    final_data_page(app_dict)
    
if __name__ == '__main__':
    main()
