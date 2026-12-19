-- SQLite: DISTINCT removes identical replicas; conflicting inputs are rejected separately.
WITH shipment AS (
 SELECT DISTINCT shipment_id,region,units FROM regional_input
 WHERE source IN (SELECT source FROM active_sources)
), active_cost AS (
 SELECT DISTINCT shipment_token, cost FROM cost_obs WHERE source IN (SELECT source FROM active_sources)
), active_map AS (
 SELECT DISTINCT shipment_token, shipment_id FROM crosswalk WHERE source IN (SELECT source FROM active_sources)
), linked AS (
 SELECT DISTINCT m.shipment_id, c.cost
 FROM active_cost c JOIN active_map m USING(shipment_token)
 JOIN shipment s USING(shipment_id)
), group_stats AS (
 SELECT s.region, COUNT(DISTINCT s.shipment_id) AS n, SUM(l.cost) AS total_cost,
        SUM(s.units) AS units, SUM(l.cost)/SUM(s.units) AS mean_cost
 FROM linked l JOIN shipment s USING(shipment_id) GROUP BY s.region
),
region_rows AS (SELECT r.region, COALESCE(g.n,0) AS n, g.total_cost, g.units, g.mean_cost, r.population_weight
FROM region r LEFT JOIN group_stats g USING(region))
SELECT region,n,total_cost,units,mean_cost,population_weight FROM region_rows
UNION ALL
SELECT 2,SUM(n),SUM(total_cost),SUM(units),CASE WHEN COUNT(mean_cost)=COUNT(*) THEN SUM(mean_cost*population_weight) END,1.0 FROM region_rows
ORDER BY region;

