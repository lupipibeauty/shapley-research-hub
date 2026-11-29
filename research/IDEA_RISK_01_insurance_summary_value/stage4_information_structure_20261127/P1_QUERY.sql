-- DESIGN_ONLY_UNRUN. Fixed candidate Q; NOT PERILS internal SQL.
-- Frozen example parameters: exposure period 2019 and extratropical windstorm.
-- Change neither SELECT logic nor output skeleton across coalitions.
WITH exposure_provider_cell AS (
 SELECT x.provider_id,x.region_id,x.lob_id,SUM(x.tiv) AS provider_tiv,
        COUNT(*) AS provider_locations
 FROM Exposure x JOIN Account a
   ON x.provider_id=a.provider_id AND x.account_id=a.account_id
 JOIN coalition_members cm ON x.provider_id=cm.provider_id
 JOIN Region r ON x.region_id=r.region_id
 JOIN LOB l ON x.lob_id=l.lob_id
 WHERE x.period=2019
 GROUP BY x.provider_id,x.region_id,x.lob_id
), exposure_cell AS (
 SELECT region_id,lob_id,SUM(provider_tiv) AS sample_tiv,
        SUM(provider_locations) AS location_count,COUNT(*) AS exposed_providers
 FROM exposure_provider_cell GROUP BY region_id,lob_id
), premium_lob AS (
 SELECT p.lob_id, SUM(p.premium) AS sample_premium
 FROM ProviderPremium p JOIN coalition_members cm USING(provider_id)
 WHERE p.period=2019 GROUP BY p.lob_id
), exposure_lob AS (
 SELECT lob_id, SUM(sample_tiv) AS lob_tiv FROM exposure_cell GROUP BY lob_id
), loss_cell AS (
 SELECT e.event_id,e.region_id,e.lob_id,SUM(e.loss) AS sample_loss,
        COUNT(DISTINCT e.provider_id) AS loss_submissions
 FROM EventLoss e JOIN Event ev ON e.event_id=ev.event_id
 JOIN exposure_provider_cell ep ON e.provider_id=ep.provider_id
     AND e.region_id=ep.region_id AND e.lob_id=ep.lob_id
 JOIN Region r ON e.region_id=r.region_id
 JOIN LOB l ON e.lob_id=l.lob_id
 WHERE ev.period=2019 AND ev.hazard='EXTRATROPICAL_WINDSTORM'
 GROUP BY e.event_id,e.region_id,e.lob_id
), unmatched_loss AS (
 SELECT e.event_id,e.region_id,e.lob_id,COUNT(*) AS unmatched_loss_rows
 FROM EventLoss e JOIN Event ev ON e.event_id=ev.event_id
 JOIN coalition_members cm ON e.provider_id=cm.provider_id
 LEFT JOIN exposure_provider_cell ep ON e.provider_id=ep.provider_id
     AND e.region_id=ep.region_id AND e.lob_id=ep.lob_id
 WHERE ev.period=2019 AND ev.hazard='EXTRATROPICAL_WINDSTORM'
   AND ep.provider_id IS NULL
 GROUP BY e.event_id,e.region_id,e.lob_id
), cell AS (
 SELECT ev.event_id,r.region_id,l.lob_id,m.market_premium,
        x.sample_tiv,x.location_count,x.exposed_providers,
        el.lob_tiv,p.sample_premium,lc.sample_loss,lc.loss_submissions,
        COALESCE(ul.unmatched_loss_rows,0) AS unmatched_loss_rows,
        CASE WHEN x.sample_tiv>0 AND el.lob_tiv>0
                   AND p.sample_premium>0 AND m.market_premium>0
             THEN p.sample_premium*x.sample_tiv/(el.lob_tiv*m.market_premium)
             ELSE NULL END AS coverage
 FROM Event ev CROSS JOIN Region r CROSS JOIN LOB l
 LEFT JOIN MarketBenchmark m ON m.period=2019 AND m.region_id=r.region_id AND m.lob_id=l.lob_id
 LEFT JOIN exposure_cell x ON x.region_id=r.region_id AND x.lob_id=l.lob_id
 LEFT JOIN exposure_lob el ON el.lob_id=l.lob_id
 LEFT JOIN premium_lob p ON p.lob_id=l.lob_id
 LEFT JOIN loss_cell lc ON lc.event_id=ev.event_id AND lc.region_id=r.region_id AND lc.lob_id=l.lob_id
 LEFT JOIN unmatched_loss ul ON ul.event_id=ev.event_id AND ul.region_id=r.region_id AND ul.lob_id=l.lob_id
 WHERE ev.period=2019 AND ev.hazard='EXTRATROPICAL_WINDSTORM'
), valid AS (
 SELECT *, CASE WHEN coverage>0 THEN sample_tiv/coverage ELSE NULL END AS industry_exposure,
        CASE WHEN coverage>0 AND loss_submissions=exposed_providers
                  THEN sample_loss/coverage ELSE NULL END AS industry_loss
 FROM cell
)
SELECT event_id,region_id,lob_id,market_premium,sample_tiv,location_count,
       exposed_providers,lob_tiv,sample_premium,sample_loss,loss_submissions,unmatched_loss_rows,
       coverage,industry_exposure,industry_loss,
       CASE WHEN industry_exposure>0 AND industry_loss IS NOT NULL
             THEN industry_loss/industry_exposure ELSE NULL END AS loss_rate,
       CASE WHEN unmatched_loss_rows>0 THEN 'SOURCE_MISMATCH'
            WHEN market_premium IS NULL THEN 'NO_MARKET_BENCHMARK'
            WHEN sample_tiv IS NULL THEN 'NO_EXPOSURE_SUBMISSION'
            WHEN coverage IS NULL THEN 'NOT_ESTIMABLE_COVERAGE'
            WHEN loss_submissions IS NULL OR loss_submissions<>exposed_providers
                 THEN 'MISSING_LOSS_SUBMISSION'
            ELSE 'ESTIMABLE' END AS report_status
FROM valid ORDER BY event_id,region_id,lob_id;
