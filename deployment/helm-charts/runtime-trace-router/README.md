# runtime-trace-router

runtime-trace-router:
RTR application source boundary

purpose:
trace routing and policy enforcement worker

runtime:
head-based routing decisions

dependency:
OTLP traces with baggage

future:
tail sampling hints upstream

failure:
traces reach wrong backend shard
