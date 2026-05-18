# telemetry-ingestion-gateway

telemetry-ingestion-gateway:
TIG application source boundary

purpose:
ingestion API implementation

runtime:
HTTP/gRPC ingest; forwards/internal OTLP

dependency:
OTel SDK → agent

future:
rate limits; auth middleware

failure:
platform-ingestion Deployment empty
