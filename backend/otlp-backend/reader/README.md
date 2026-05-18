# reader

reader:
telemetry query API boundary

purpose:
serve read path for APIs and Grafana

runtime:
query processors hit storage indexes

dependency:
writer-persisted data; identity auth for read

future:
trace query API; metric query facade

failure:
control plane cannot fetch historical signals
