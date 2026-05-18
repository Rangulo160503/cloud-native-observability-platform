# networkpolicies.yaml — line parse

Source: `networkpolicies.yaml`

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
`apiVersion: networking.k8s.io/v1`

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
`kind: NetworkPolicy`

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
`  name: default-deny-all`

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
`  namespace: platform-observability`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 7:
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

Line 8:
`  podSelector: {}`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 9:
`  policyTypes: [Ingress, Egress]`

policyTypes:
NP directions

runtime:
Ingress and/or Egress rules

dependency:
CNI enforcement

failure:
default deny if only deny policy
---

Line 10:
``

---

Line 11:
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

Line 12:
`apiVersion: networking.k8s.io/v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 13:
`kind: NetworkPolicy`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 14:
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

Line 15:
`  name: allow-dns-egress`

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
`  namespace: platform-observability`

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

Line 18:
`  podSelector: {}`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 19:
`  policyTypes: [Egress]`

policyTypes:
NP directions

runtime:
Ingress and/or Egress rules

dependency:
CNI enforcement

failure:
default deny if only deny policy
---

Line 20:
`  egress:`

egress:
outbound allow rules

runtime:
permitted destinations/ports

dependency:
CNI

failure:
blocked → OTLP/DNS fail
---

Line 21:
`    - to:`

- to:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`        - namespaceSelector:`

- namespaceSelector:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`            matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
`              kubernetes.io/metadata.name: kube-system`

kubernetes.io/metadata.name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 25:
`      ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`        - port: 53`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 27:
`          protocol: UDP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
`        - port: 53`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 29:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 30:
``

---

Line 31:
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

Line 32:
`apiVersion: networking.k8s.io/v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 33:
`kind: NetworkPolicy`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 34:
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

Line 35:
`  name: allow-otlp-egress-to-otel-system`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 36:
`  namespace: platform-observability`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 37:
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

Line 38:
`  podSelector: {}`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 39:
`  policyTypes: [Egress]`

policyTypes:
NP directions

runtime:
Ingress and/or Egress rules

dependency:
CNI enforcement

failure:
default deny if only deny policy
---

Line 40:
`  egress:`

egress:
outbound allow rules

runtime:
permitted destinations/ports

dependency:
CNI

failure:
blocked → OTLP/DNS fail
---

Line 41:
`    - to:`

- to:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 42:
`        - namespaceSelector:`

- namespaceSelector:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 43:
`            matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
`              kubernetes.io/metadata.name: platform-otel-system`

kubernetes.io/metadata.name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 45:
`      ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`        - port: 4317`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 47:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 48:
`        - port: 4318`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 49:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
``

---

Line 51:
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

Line 52:
`apiVersion: networking.k8s.io/v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 53:
`kind: NetworkPolicy`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 54:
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

Line 55:
`  name: allow-ingress-from-platform-pods`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 56:
`  namespace: platform-otel-system`

namespace:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 57:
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

Line 58:
`  podSelector:`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 59:
`    matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 60:
`      app.kubernetes.io/name: otel-collector-gateway`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 61:
`  policyTypes: [Ingress]`

policyTypes:
NP directions

runtime:
Ingress and/or Egress rules

dependency:
CNI enforcement

failure:
default deny if only deny policy
---

Line 62:
`  ingress:`

ingress:
inbound allow rules

runtime:
who can connect to pods

dependency:
CNI

failure:
blocked → gateway unreachable
---

Line 63:
`    - from:`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 64:
`        - namespaceSelector:`

- namespaceSelector:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 65:
`            matchExpressions:`

matchExpressions:
key `matchExpressions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 66:
`              - key: platform.runtime/layer`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 67:
`                operator: In`

operator:
key `operator`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 68:
`                values: [application, observability, identity, backend]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 69:
`      ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 70:
`        - port: 4317`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 71:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 72:
`        - port: 4318`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 73:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
