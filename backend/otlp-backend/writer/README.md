# writer

writer:
telemetry persistence boundary

purpose:
persist processed signals into storage

runtime:
final backend pipeline stage

dependency:
processed telemetry batches from processor

future:
ClickHouse writers; object storage sinks; cold storage export

failure:
signals dropped before persistence
