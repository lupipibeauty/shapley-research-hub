-- DESIGN_ONLY_UNRUN, 2026-11-27. Research schema; NOT PERILS internal schema.
-- This file was drafted for analysis and has not been executed this round.
CREATE TABLE Provider(provider_id VARCHAR PRIMARY KEY);
CREATE TABLE Region(region_id VARCHAR PRIMARY KEY, parent_region_id VARCHAR);
CREATE TABLE LOB(lob_id VARCHAR PRIMARY KEY);
CREATE TABLE Event(event_id VARCHAR PRIMARY KEY, hazard VARCHAR, event_date DATE, period INTEGER);
CREATE TABLE Account(provider_id VARCHAR, account_id VARCHAR,
  PRIMARY KEY(provider_id,account_id));
CREATE TABLE Exposure(provider_id VARCHAR, location_id VARCHAR, account_id VARCHAR,
  period INTEGER, region_id VARCHAR, lob_id VARCHAR, tiv DECIMAL(20,2),
  PRIMARY KEY(provider_id,location_id,period));
CREATE TABLE ProviderPremium(provider_id VARCHAR, period INTEGER, lob_id VARCHAR,
  premium DECIMAL(20,2), PRIMARY KEY(provider_id,period,lob_id));
-- A present row with loss=0 reports a genuine zero. An absent row means no submission.
CREATE TABLE EventLoss(provider_id VARCHAR, event_id VARCHAR, region_id VARCHAR,
  lob_id VARCHAR, loss DECIMAL(20,2),
  PRIMARY KEY(provider_id,event_id,region_id,lob_id));
CREATE TABLE MarketBenchmark(period INTEGER, region_id VARCHAR, lob_id VARCHAR,
  market_premium DECIMAL(20,2),
  PRIMARY KEY(period,region_id,lob_id));
CREATE TABLE ReportVersion(version_id VARCHAR PRIMARY KEY, period INTEGER,
  hazard VARCHAR, released_on DATE);
-- Only this table varies between theoretical coalition evaluations.
CREATE TABLE coalition_members(provider_id VARCHAR PRIMARY KEY);
