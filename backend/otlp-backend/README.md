# otlp-backend

otlp-backend:
OTLP signal backend pipeline root

purpose:
multi-stage backend after collector export

runtime:
gateway → acceptor → processor → writer; reader for queries

dependency:
otel-collector-gateway BACKEND_OTLP_ENDPOINT

future:
multi-tenant routing; auth at acceptor

failure:
traces/metrics/logs dropped at gateway queue
