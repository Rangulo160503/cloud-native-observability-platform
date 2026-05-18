# platform-backend.yaml — line parse

Source: `platform-backend.yaml`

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
`  name: platform-backend`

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
`    Observability backend — acceptor/processor/writer/reader + Prometheus + Grafana.`

Observability backend — acceptor/process:
remote state config

runtime:
S3+Dynamo lock

dependency:
terraform init

failure:
local state fork risk
---

Line 12:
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

Line 13:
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

Line 14:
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

Line 15:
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

Line 16:
`      namespace: platform-backend`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 17:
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

Line 18:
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

Line 19:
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

Line 20:
`    - group: monitoring.coreos.com`

- group:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 21:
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

Line 22:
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

Line 23:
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

Line 24:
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

Line 25:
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

Line 26:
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

Line 27:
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

Line 28:
`        - p, proj:platform-backend:deployer, applications, sync, platform-backend/*, allow`

- p, proj:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 29:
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

Line 30:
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

Line 31:
`        - sre`

- sre:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
