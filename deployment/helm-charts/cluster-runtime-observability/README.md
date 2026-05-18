# cluster-runtime-observability

cluster-runtime-observability:
cluster observability agent source boundary

purpose:
kube-state-metrics style emitters

runtime:
cluster-level metrics via OTLP

dependency:
otel agent DaemonSet

future:
Kubernetes events exporter

failure:
missing cluster SLO metrics
