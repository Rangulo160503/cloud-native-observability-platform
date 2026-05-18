# templates

templates:
agent Kubernetes object templates

purpose:
DaemonSet/ConfigMap/RBAC/Service render

runtime:
node-local collector pods

dependency:
values.yaml + observability/otel-collector-agent/config.yaml semantics

future:
hostNetwork option; additional receivers

failure:
helm template yields no DaemonSet
