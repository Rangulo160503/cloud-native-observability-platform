# acceptor

acceptor:
telemetry ingestion boundary

purpose:
receive OTLP payloads from collectors

runtime:
first backend hop after collector export

dependency:
OTLP exporters from gateway collectors

future:
authentication; tenant routing; rate limiting

failure:
telemetry never enters backend processing
