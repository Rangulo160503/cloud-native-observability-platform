# base

base:
cluster-wide baseline policies

purpose:
namespaces + default-deny NetworkPolicies

runtime:
bootstrap applies before Helm

dependency:
CNI with NetworkPolicy support

future:
additional namespace tiers

failure:
OTLP blocked by implicit allow-all confusion
