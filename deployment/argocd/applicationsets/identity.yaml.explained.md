# identity.yaml — line parse

Source: `identity.yaml`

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
`kind: ApplicationSet`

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
`  name: identity`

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

Line 8:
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

Line 9:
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

Line 10:
`  goTemplate: true`

goTemplate:
Go text/template

runtime:
template syntax for names/paths

dependency:
ApplicationSet

failure:
missingkey=error fails fast
---

Line 11:
`  goTemplateOptions: ["missingkey=error"]`

goTemplateOptions:
Go text/template

runtime:
template syntax for names/paths

dependency:
ApplicationSet

failure:
missingkey=error fails fast
---

Line 12:
`  generators:`

generators:
ApplicationSet inputs

runtime:
list/matrix/cluster generators

dependency:
ApplicationSet controller

failure:
empty → no apps
---

Line 13:
`    - clusters:`

- clusters:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 14:
`        selector:`

selector:
key `selector`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 15:
`          matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
`            platform.runtime/role: identity`

platform.runtime/role:
key `platform.runtime/role`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
`  template:`

template:
Application blueprint

runtime:
Go template per generator row

dependency:
ApplicationSet

failure:
render error → no app
---

Line 18:
`    metadata:`

metadata:
object identity block

runtime:
name/namespace/labels/finalizers

dependency:
all controllers

failure:
duplicate name → apply conflict
---

Line 19:
`      name: 'identity-runtime-gateway-{{ index .metadata.labels "platform.runtime/env" }}-{{ .name }}'`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 20:
`      labels:`

labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 21:
`        app.kubernetes.io/name: identity-runtime-gateway`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 22:
`        app.kubernetes.io/part-of: platform-observability-runtime`

app.kubernetes.io/part-of:
key `app.kubernetes.io/part-of`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 23:
`    spec:`

spec:
desired state

runtime:
controller reconciles to spec

dependency:
Argo / kube-controller

failure:
drift until selfHeal
---

Line 24:
`      project: platform-identity`

project:
Argo AppProject

runtime:
RBAC + repo allow list

dependency:
Argo CD

failure:
denied sync if project blocks
---

Line 25:
`      source:`

source:
key `source`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`        repoURL: https://github.com/<org>/platform-observability-runtime.git`

repoURL:
Git remote

runtime:
source of truth for manifests

dependency:
Argo repo-server

failure:
invalid URL → sync error
---

Line 27:
`        targetRevision: main`

targetRevision:
Git ref

runtime:
branch/tag/commit to render

dependency:
Argo

failure:
wrong ref → old/missing manifests
---

Line 28:
`        path: deployment/helm-charts/identity-runtime-gateway`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 29:
`        helm:`

helm:
key `helm`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 30:
`          valueFiles:`

valueFiles:
key `valueFiles`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 31:
`            - 'values.yaml'`

- 'values.yaml':
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 32:
`            - 'values-{{ index .metadata.labels "platform.runtime/env" }}.yaml'`

- 'values-{{ index .metadata.labels "pla:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 33:
`      destination:`

destination:
deploy target

runtime:
cluster + namespace for apply

dependency:
Argo application-controller

failure:
wrong cluster → wrong env
---

Line 34:
`        server: '{{ .server }}'`

server:
K8s API URL

runtime:
which cluster receives manifests

dependency:
Argo cluster secret

failure:
unreachable → sync failed
---

Line 35:
`        namespace: platform-identity`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 36:
`      syncPolicy:`

syncPolicy:
automation rules

runtime:
prune/selfHeal/auto-sync

dependency:
Argo

failure:
manual if absent
---

Line 37:
`        automated:`

automated:
auto sync trigger

runtime:
sync on Git change without UI

dependency:
Argo

failure:
false=requires manual sync
---

Line 38:
`          prune: false`

prune:
Git-sync orphan deletion switch

false:
removed manifests are NOT deleted from cluster

runtime:
Keycloak Deployment/PVC/Secrets remain if ApplicationSet entry deleted

dependency:
manual uninstall required for identity teardown

failure:
if true → realm data destroyed on Git removal
---

Line 39:
`          selfHeal: true`

selfHeal:
drift correction

runtime:
true=revert manual kubectl edits

dependency:
Argo

failure:
false=cluster drift persists
---

Line 40:
`        syncOptions:`

syncOptions:
key `syncOptions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
`          - CreateNamespace=true`

- CreateNamespace=true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
