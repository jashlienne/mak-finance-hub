-- Run once as postgres BEFORE migrate. Change the passwords first.
-- migrator: owns the schema (used only for migrate). app: what Django runs as (no DDL, no DELETE on locked tables).
CREATE ROLE mak_migrator LOGIN PASSWORD 'change-me-migrator';
CREATE ROLE mak_app LOGIN PASSWORD 'change-me-app';
GRANT ALL PRIVILEGES ON DATABASE mak_finance TO mak_migrator;
