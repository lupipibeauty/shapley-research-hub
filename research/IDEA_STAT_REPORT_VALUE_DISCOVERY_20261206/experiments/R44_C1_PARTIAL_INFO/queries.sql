WITH m AS (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk JOIN selected_map USING(shipment_id)),
 linked AS (SELECT DISTINCT m.shipment_id,s.region,c.cost FROM cost_obs c JOIN m USING(shipment_token) JOIN shipment s USING(shipment_id) WHERE c.source='D0' OR (c.source='A' AND m.shipment_id IN (SELECT shipment_id FROM submitted))) SELECT region,COUNT(*) AS n,SUM(cost) AS total,AVG(cost) AS mean FROM linked GROUP BY region ORDER BY region;
WITH m AS (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk JOIN selected_map USING(shipment_id)),
 linked AS (SELECT DISTINCT m.shipment_id,s.region,c.cost FROM cost_obs c JOIN m USING(shipment_token) JOIN shipment s USING(shipment_id) WHERE c.source='D0' OR (c.source='A' AND m.shipment_id IN (SELECT shipment_id FROM submitted))) SELECT COUNT(*) FROM linked JOIN submitted USING(shipment_id) WHERE region=0;
-- Researcher-only ground truth, NOT available to platform:
WITH m AS (SELECT DISTINCT shipment_token,shipment_id FROM crosswalk JOIN selected_map USING(shipment_id)),
 linked AS (SELECT DISTINCT m.shipment_id,s.region,c.cost FROM cost_obs c JOIN m USING(shipment_token) JOIN shipment s USING(shipment_id) WHERE c.source='D0' OR (c.source='A' AND m.shipment_id IN (SELECT shipment_id FROM submitted))) SELECT COUNT(*) FROM linked JOIN private_ids USING(shipment_id) WHERE region=0;
