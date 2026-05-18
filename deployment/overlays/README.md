# overlays

overlays:
Kustomize environment patches

purpose:
compose base + cloud/env deltas

runtime:
kubectl apply -k patches namespaces/policies

dependency:
base/ before Helm

future:
per-tenant overlays

failure:
wrong env labels on cluster
