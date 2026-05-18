# scenario-04-dns-resolution

scenario-04-dns-resolution:
DNS egress break lab

purpose:
CoreDNS unreachable from platform-observability

runtime:
OTLP hostnames fail resolve

dependency:
allow-dns-egress policy

future:
ndots tuning cases

failure:
intermittent export failures
