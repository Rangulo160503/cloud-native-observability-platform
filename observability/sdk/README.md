# sdk

sdk:
application instrumentation layer

purpose:
resource attributes and OTLP exporter setup for apps

runtime:
services/ code emits traces at runtime

dependency:
otel-collector-agent OTLP :4317

future:
language SDK snippets; auto-instrumentation packs

failure:
missing service.name breaks gateway tail_sampling policies
