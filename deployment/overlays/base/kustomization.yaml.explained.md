# kustomization.yaml — line parse

Source: `kustomization.yaml`

Line 1:
`apiVersion: kustomize.config.k8s.io/v1beta1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 2:
`kind: Kustomization`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 3:
``

---

Line 4:
`resources:`

resources:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 5:
`  - namespaces.yaml`

- namespaces.yaml:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 6:
`  - networkpolicies.yaml`

- networkpolicies.yaml:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
``

---

Line 8:
`commonLabels:`

commonLabels:
key `commonLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 9:
`  app.kubernetes.io/part-of: platform-observability-runtime`

app.kubernetes.io/part-of:
key `app.kubernetes.io/part-of`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 10:
`  platform.runtime/layer: deployment`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`  platform.runtime/managed-by: argocd`

platform.runtime/managed-by:
key `platform.runtime/managed-by`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
