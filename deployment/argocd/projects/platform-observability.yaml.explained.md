# platform-observability.yaml — line parse

Source: `platform-observability.yaml`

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
`  name: platform-observability`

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
`    platform.runtime/owner: platform-engineering`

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
`    Application services in the business layer: ingestion, onboarding,`

Application services in the business layer:
key `Application services in the business layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 12:
`    routing, control-plane, cluster-runtime-observability.`

routing, control-plane, cluster-runtime-:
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
`      namespace: platform-observability`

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

Line 19:
`      namespace: platform-runtime`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 20:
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

Line 21:
`      namespace: platform-onboarding`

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

Line 23:
`      namespace: platform-ingestion`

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

Line 25:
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

Line 26:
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

Line 27:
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

Line 28:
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

Line 29:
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

Line 30:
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

Line 31:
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

Line 32:
`      description: Sync + override permissions for observability-engineering.`

description:
key `description`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 33:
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

Line 34:
`        - p, proj:platform-observability:deployer, applications, sync, platform-observability/*, allow`

- p, proj:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 35:
`        - p, proj:platform-observability:deployer, applications, override, platform-observability/*, allow`

- p, proj:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 36:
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

Line 37:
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
