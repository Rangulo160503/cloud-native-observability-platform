# otel-collector-agent

otel-collector-agent:
node agent collector config

purpose:
DaemonSet-equivalent OTel config

runtime:
per-node OTLP + hostmetrics + kubeletstats + filelog

dependency:
pod SDK OTLP; Helm daemonset

future:
eBPF receiver option

failure:
node blind; no per-node metrics
