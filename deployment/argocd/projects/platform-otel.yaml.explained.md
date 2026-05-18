# platform-otel.yaml — line parse

Source: `platform-otel.yaml`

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
`kind: AppProject`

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
`  name: platform-otel`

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
`    platform.runtime/owner: observability-engineering`

platform.runtime/owner:
key `platform.runtime/owner`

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
`  description: |`

description:
key `description`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`    OpenTelemetry agent (DaemonSet) + gateway (Deployment). Highest blast`

OpenTelemetry agent (DaemonSet) + gatewa:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 12:
`    radius — restricted to observability engineering.`

radius — restricted to observability eng:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 13:
`  sourceRepos:`

sourceRepos:
key `sourceRepos`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 14:
`    - https://github.com/<org>/platform-observability-runtime.git`

- https:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 15:
`  destinations:`

destinations:
deploy target

runtime:
cluster + namespace for apply

dependency:
Argo application-controller

failure:
wrong cluster → wrong env
---

Line 16:
`    - server: '*'`

- server:
K8s API URL

runtime:
which cluster receives manifests

dependency:
Argo cluster secret

failure:
unreachable → sync failed
---

Line 17:
`      namespace: platform-otel-system`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 18:
`  clusterResourceWhitelist:`

clusterResourceWhitelist:
key `clusterResourceWhitelist`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 19:
`    - group: ''`

- group:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
`      kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 21:
`    - group: rbac.authorization.k8s.io`

- group:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`      kind: ClusterRole`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 23:
`    - group: rbac.authorization.k8s.io`

- group:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 24:
`      kind: ClusterRoleBinding`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 25:
`  namespaceResourceWhitelist:`

namespaceResourceWhitelist:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 26:
`    - group: '*'`

- group:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 27:
`      kind: '*'`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 28:
`  roles:`

roles:
key `roles`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`    - name: deployer`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 30:
`      policies:`

policies:
key `policies`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 31:
`        - p, proj:platform-otel:deployer, applications, sync, platform-otel/*, allow`

- p, proj:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 32:
`      groups:`

groups:
key `groups`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 33:
`        - observability-engineering`

- observability-engineering:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
