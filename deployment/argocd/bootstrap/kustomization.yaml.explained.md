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
`namespace: argocd`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 5:
``

---

Line 6:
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

Line 7:
`  - 00-namespace.yaml`

- 00-namespace.yaml:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 8:
`  - https://raw.githubusercontent.com/argoproj/argo-cd/v2.13.1/manifests/ha/install.yaml`

- https:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 9:
`  - 20-rbac.yaml`

- 20-rbac.yaml:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 10:
``

---

Line 11:
`patches:`

patches:
key `patches`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 12:
`  - path: argocd-cmd-params-patch.yaml`

- path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 13:
`    target:`

target:
key `target`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 14:
`      kind: ConfigMap`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 15:
`      name: argocd-cmd-params-cm`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 16:
``

---

Line 17:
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

Line 18:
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

Line 19:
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

Line 20:
`  platform.runtime/owner: platform-engineering`

platform.runtime/owner:
key `platform.runtime/owner`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
