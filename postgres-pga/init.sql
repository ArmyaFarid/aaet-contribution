CREATE DATABASE aaet_contribution;
CREATE USER aaet_contribution_app WITH PASSWORD 'aaet_contribution_app_local';
GRANT ALL PRIVILEGES ON DATABASE aaet_contribution TO aaet_contribution_app;
\c aaet_contribution
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
GRANT ALL ON SCHEMA public TO aaet_contribution_app;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO aaet_contribution_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO aaet_contribution_app;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO aaet_contribution_app;
