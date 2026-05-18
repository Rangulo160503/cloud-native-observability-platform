# observability

observability:
OpenTelemetry canonical config tree

purpose:
collector YAML + pipeline slices + stage dirs

runtime:
signal → receiver → processor → export

dependency:
deployment otel Helm charts copy semantics

future:
vendor-neutral pipeline library

failure:
Helm drift from canonical behavior
