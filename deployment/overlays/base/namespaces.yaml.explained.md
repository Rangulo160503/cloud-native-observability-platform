# namespaces.yaml — line parse

Source: `namespaces.yaml`

Line 1:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 2:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 3:
`kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 4:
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

Line 5:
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
`    platform.runtime/layer: application`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 8:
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

Line 9:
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

Line 10:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 11:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 12:
`kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 13:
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

Line 14:
`  name: platform-ingestion`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 15:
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

Line 16:
`    platform.runtime/layer: application`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
`    platform.runtime/tier: data-plane`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 18:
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

Line 19:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 21:
`kind: Namespace`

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

Line 23:
`  name: platform-runtime`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 24:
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

Line 25:
`    platform.runtime/layer: application`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`    platform.runtime/tier: data-plane`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 27:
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

Line 28:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 29:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 30:
`kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 31:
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

Line 32:
`  name: platform-onboarding`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 33:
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

Line 34:
`    platform.runtime/layer: application`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 35:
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

Line 36:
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

Line 37:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 38:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 39:
`kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 40:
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

Line 41:
`  name: platform-identity`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 42:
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

Line 43:
`    platform.runtime/layer: identity`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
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

Line 45:
`    platform.runtime/owner: platform-security`

platform.runtime/owner:
key `platform.runtime/owner`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 47:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 48:
`kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 49:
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

Line 50:
`  name: platform-otel-system`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 51:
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

Line 52:
`    platform.runtime/layer: observability`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 53:
`    platform.runtime/tier: data-plane`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 54:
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

Line 55:
`---`

---:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 56:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 57:
`kind: Namespace`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 58:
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

Line 59:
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

Line 60:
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

Line 61:
`    platform.runtime/layer: backend`

platform.runtime/layer:
key `platform.runtime/layer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 62:
`    platform.runtime/tier: data-plane`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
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
