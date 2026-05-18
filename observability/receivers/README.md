# receivers

receivers:
telemetry ingress layer

purpose:
define how signals enter the collector

runtime:
executed at pipeline entry; OTLP listen ports open

dependency:
downstream processors/ and service.pipelines.receivers

future:
split OTLP vs hostmetrics vs kubeletstats files

failure:
signals never enter pipeline
