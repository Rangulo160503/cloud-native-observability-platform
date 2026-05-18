# platform-services.yaml — line parse

Source: `platform-services.yaml`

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
`  name: platform-services`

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
`                - service: telemetry-ingestion-gateway`

- service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 18:
`                  namespace: platform-ingestion`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 19:
`                  chart: telemetry-ingestion-gateway`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 20:
`                - service: onboarding-metadata-service`

- service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 21:
`                  namespace: platform-onboarding`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 22:
`                  chart: onboarding-metadata-service`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 23:
`                - service: runtime-trace-router`

- service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 24:
`                  namespace: platform-runtime`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 25:
`                  chart: runtime-trace-router`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`                - service: observability-control-plane`

- service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 27:
`                  namespace: platform-observability`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 28:
`                  chart: observability-control-plane`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`                - service: cluster-runtime-observability`

- service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 30:
`                  namespace: platform-observability`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 31:
`                  chart: cluster-runtime-observability`

chart:
key `chart`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 32:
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

Line 33:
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

Line 34:
`                matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 35:
`                  platform.runtime/role: app`

platform.runtime/role:
key `platform.runtime/role`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 36:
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

Line 37:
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

Line 38:
`      name: '{{ .service }}-{{ index .metadata.labels "platform.runtime/env" }}-{{ .name }}'`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 39:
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

Line 40:
`        app.kubernetes.io/name: '{{ .service }}'`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 41:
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

Line 42:
`        platform.runtime/env: '{{ index .metadata.labels "platform.runtime/env" }}'`

platform.runtime/env:
key `platform.runtime/env`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 43:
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

Line 44:
`      project: platform-observability`

project:
Argo AppProject

runtime:
RBAC + repo allow list

dependency:
Argo CD

failure:
denied sync if project blocks
---

Line 45:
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

Line 46:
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

Line 47:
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

Line 48:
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

Line 49:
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

Line 50:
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

Line 51:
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

Line 52:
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

Line 53:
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

Line 54:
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

Line 55:
`        namespace: '{{ .namespace }}'`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 56:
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

Line 57:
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

Line 58:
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

Line 59:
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

Line 60:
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

Line 61:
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

Line 62:
`          - ApplyOutOfSyncOnly=true`

- ApplyOutOfSyncOnly=true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
