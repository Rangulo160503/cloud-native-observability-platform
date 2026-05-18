# pipelines

pipelines:
single-signal pipeline slices

purpose:
traces/metrics/logs yaml for validate/diff

runtime:
otelcontribcol --config dry-run

dependency:
same env vars as gateway

future:
ci policy tests per signal

failure:
invalid yaml blocks release
