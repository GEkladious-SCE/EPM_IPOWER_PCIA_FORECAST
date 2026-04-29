def get_sf_query(name):

    # Raw Data Queries
    if name == 'q_contract_resource':
        return """

    select * from ( 
            
    SELECT DISTINCT CNTRCT_ID AS Agreement_ID,CNTRCT_ID AS Confirm_ID,CP_NAME AS Contract_Resource_Name,C_SOLICITATION,C_PRDCT_TYP,C_TECH_DTL,CP_PHY_SITE_COUNTY AS LOCATION,
    
    C_ERRA_CAM AS Cost_Recovery_Mechanism,C_PCIA_VNTG,CNTRCT_SIGN_DATE,C_CMMRCL_OPS_DT,CNTRCT_END_DATE,C_VLNTRY_ALLOC_ELGBL,
    
    RES.RSRC_ID,DH.LOCAL_CAPACITY_AREA,RA_CATEGORY,CNTRCT_TYPE
    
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
    
    --AND C_PCIA_VNTG LIKE ANY ('%PABA%', '%SPLIT%')
    AND C_PCIA_VNTG LIKE ANY ('%PABA%')

    --AND C_PCIA_VNTG NOT LIKE  ('%CAM%')
    -- maybe we add a fillter to execlude REC sales, Tasha to check with Eric.

    
    
    AND C_CNTRCT_STATUS IN ('Active','Effective')
    
    --AND DH.DEAL_TYPE IN ('PWR-RA-PLACHLDR','PWR-RA')
    
    --AND CURRENT_DATE BETWEEN DH.START_DATE AND DH.MATURITY_DATE
    
    ORDER BY CNTRCT_ID
    )
    where  CNTRCT_TYPE NOT LIKE  ('%EEI%')

        """

    elif name == 'q_out_of_state':
        return """

         SELECT DISTINCT CNTRCT_ID AS Agreement_ID,CNTRCT_ID AS Confirm_ID,CP_NAME AS Contract_Resource_Name,C_SOLICITATION,C_PRDCT_TYP,C_TECH_DTL,CP_PHY_SITE_COUNTY AS LOCATION,
    
    C_ERRA_CAM AS Cost_Recovery_Mechanism,C_PCIA_VNTG,CNTRCT_SIGN_DATE,C_CMMRCL_OPS_DT,CNTRCT_END_DATE,C_VLNTRY_ALLOC_ELGBL,
    
    RES.RSRC_ID,DH.LOCAL_CAPACITY_AREA,RA_CATEGORY
    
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

    WHERE C_OUT_OF_STATE = 'Yes'
    
    ORDER BY CNTRCT_ID

        
        """
 
    elif name == 'q_Revenue':
        return """
         
Select RES_C.CONTRACT_IDs,c_pcia_vntg,C_ERRA_CAM, REV. * from 

(

        Select SETLMT_ALLOCN_MO_TRD_PER_NAM ,SETLMT_POS_NAM,CHG_CD,CHG_CD_DESC,SETLMT_ALLOCN_CHG_TYP_CAT_CD,cntrct_id,

        -1*SUM(SETLMT_ALLOCN_MO_AMT) AS AMOUNT  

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

 
        """

        

    
    elif name == 'q_meter':
        return """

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
                START_DATE between '2021-01-01' and '2023-12-31'
                and 
                --not startswith("Contract ID", 'UOG')
                --and 
                --"Contract ID" <> '10839'
                --and 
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
            and DP.FLOW_MONTH >= 202101 --202401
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



        
        
        """
# Intermediate Data Queries (Optional, delete below if not needed)
    elif name == 'q_intB':
        return """
        
        """
