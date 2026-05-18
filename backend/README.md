# backend

backend:
telemetry persistence and query stack

purpose:
hosts OTLP backend stages + Prometheus + Grafana chart roots

runtime:
gateway exporters terminate into Services defined under this tree when wired

dependency:
observability gateway otlp/backend; deployment ApplicationSet backend.yaml

future:
HA backends; tenant isolation; long-term storage

failure:
gateway export succeeds with nowhere to land
