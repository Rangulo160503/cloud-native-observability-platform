# grafana

grafana:
metrics/logs visualization runtime

purpose:
Grafana Helm chart root for dashboards

runtime:
operators query Prometheus/Loki targets after sync

dependency:
prometheus datasource; platform-backend namespace

future:
SLO dashboards; trace-to-log correlation panels

failure:
no UI for on-call; manual kubectl port-forward hacks
