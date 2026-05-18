# otel-system.yaml — line parse

Source: `otel-system.yaml`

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
`  name: otel-system`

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
`    - matrix:`

- matrix:
cartesian fan-out

runtime:
combines N×M parameter sets

dependency:
ApplicationSet

failure:
typo → zero Applications
---

Line 14:
`        generators:`

generators:
ApplicationSet inputs

runtime:
list/matrix/cluster generators

dependency:
ApplicationSet controller

failure:
empty → no apps
---

Line 15:
`          - list:`

- list:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 16:
`              elements:`

elements:
key `elements`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
`                - component: otel-collector-agent`

- component:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 18:
`                  chart: otel-collector-agent`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 19:
`                - component: otel-collector-gateway`

- component:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
`                  chart: otel-collector-gateway`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 21:
`          - clusters:`

- clusters:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`              selector:`

selector:
key `selector`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 23:
`                matchExpressions:`

matchExpressions:
key `matchExpressions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
`                  - key: argocd.argoproj.io/secret-type`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 25:
`                    operator: In`

operator:
key `operator`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`                    values: [cluster]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 27:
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

Line 28:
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

Line 29:
`      name: '{{ .component }}-{{ index .metadata.labels "platform.runtime/env" }}-{{ .name }}'`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 30:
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

Line 31:
`        app.kubernetes.io/name: '{{ .component }}'`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 32:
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

Line 33:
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

Line 34:
`      project: platform-otel`

project:
Argo AppProject

runtime:
RBAC + repo allow list

dependency:
Argo CD

failure:
denied sync if project blocks
---

Line 35:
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

Line 36:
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

Line 37:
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

Line 38:
`        path: 'deployment/helm-charts/{{ .chart }}'`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 39:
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

Line 40:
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

Line 41:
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

Line 42:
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

Line 43:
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

Line 44:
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

Line 45:
`        namespace: platform-otel-system`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 46:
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

Line 47:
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

Line 48:
`          prune: true`

prune:
orphan deletion

runtime:
true=delete resources removed from Git

dependency:
Argo sync

failure:
false=ghost resources remain
---

Line 49:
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

Line 50:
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

Line 51:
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
