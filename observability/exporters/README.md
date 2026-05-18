# exporters

exporters:
telemetry egress layer

purpose:
define where signals leave the collector

runtime:
executed after batch; queues and retries apply

dependency:
requires upstream processors

future:
kafka; dual-write; per-tenant endpoints

failure:
data stuck in collector queues until dropped
