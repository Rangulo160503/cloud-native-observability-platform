# root-application.yaml — line parse

Source: `root-application.yaml`

Line 1:
`apiVersion: argoproj.io/v1alpha1`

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
`kind: Application`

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
`metadata:`

metadata:
object identity block

runtime:
name/namespace/labels/finalizers

dependency:
all controllers

failure:
duplicate name → apply conflict
---

Line 4:
`  name: platform-root`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 5:
`  namespace: argocd`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 6:
`  labels:`

labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 7:
`    app.kubernetes.io/name: platform-root`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 8:
`    app.kubernetes.io/part-of: platform-observability-runtime`

app.kubernetes.io/part-of:
key `app.kubernetes.io/part-of`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 9:
`    platform.runtime/layer: deployment`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 10:
`    platform.runtime/tier: control-plane`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`  finalizers:`

finalizers:
delete guards

runtime:
block removal until cleanup

dependency:
Argo CD cascade

failure:
stuck Terminating if controller down
---

Line 12:
`    - resources-finalizer.argocd.argoproj.io`

- resources-finalizer.argocd.argoproj.io:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 13:
`spec:`

spec:
desired state

runtime:
controller reconciles to spec

dependency:
Argo / kube-controller

failure:
drift until selfHeal
---

Line 14:
`  project: default`

project:
Argo AppProject

runtime:
RBAC + repo allow list

dependency:
Argo CD

failure:
denied sync if project blocks
---

Line 15:
`  source:`

source:
key `source`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
`    repoURL: https://github.com/<org>/platform-observability-runtime.git`

repoURL:
Git remote

runtime:
source of truth for manifests

dependency:
Argo repo-server

failure:
invalid URL → sync error
---

Line 17:
`    targetRevision: main`

targetRevision:
Git ref

runtime:
branch/tag/commit to render

dependency:
Argo

failure:
wrong ref → old/missing manifests
---

Line 18:
`    path: deployment/argocd/applicationsets`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 19:
`    directory:`

directory:
key `directory`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 20:
`      recurse: false`

recurse:
key `recurse`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 21:
`  destination:`

destination:
deploy target

runtime:
cluster + namespace for apply

dependency:
Argo application-controller

failure:
wrong cluster → wrong env
---

Line 22:
`    server: https://kubernetes.default.svc`

server:
K8s API URL

runtime:
which cluster receives manifests

dependency:
Argo cluster secret

failure:
unreachable → sync failed
---

Line 23:
`    namespace: argocd`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 24:
`  syncPolicy:`

syncPolicy:
automation rules

runtime:
prune/selfHeal/auto-sync

dependency:
Argo

failure:
manual if absent
---

Line 25:
`    automated:`

automated:
auto sync trigger

runtime:
sync on Git change without UI

dependency:
Argo

failure:
false=requires manual sync
---

Line 26:
`      prune: true`

prune:
orphan deletion

runtime:
true=delete resources removed from Git

dependency:
Argo sync

failure:
false=ghost resources remain
---

Line 27:
`      selfHeal: true`

selfHeal:
drift correction

runtime:
true=revert manual kubectl edits

dependency:
Argo

failure:
false=cluster drift persists
---

Line 28:
`    syncOptions:`

syncOptions:
key `syncOptions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`      - CreateNamespace=false`

- CreateNamespace=false:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 30:
`      - ApplyOutOfSyncOnly=true`

- ApplyOutOfSyncOnly=true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
