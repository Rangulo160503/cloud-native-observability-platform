# prometheus

prometheus:
metrics TSDB scrape and query runtime

purpose:
Prometheus stack chart root

runtime:
scrapes ServiceMonitors; remote_write optional

dependency:
otel metrics pipeline or service monitors

future:
federation; long-term remote storage

failure:
metrics only live in collector self-metrics
