# otel-collector-gateway

otel-collector-gateway:
cluster gateway collector config

purpose:
tail_sampling + k8sattributes + backend export

runtime:
all agents → gateway → backend

dependency:
K8s API; BACKEND_OTLP_ENDPOINT

future:
adaptive sampling

failure:
wrong sample rate; backend overload
