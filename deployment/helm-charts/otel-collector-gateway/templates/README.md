# templates

templates:
gateway Kubernetes object templates

purpose:
Deployment/ConfigMap/ClusterRole render

runtime:
cluster-wide sampling + export

dependency:
values.yaml + observability/otel-collector-gateway/config.yaml

future:
HPA; additional exporters

failure:
no gateway Deployment
