# cluster.yaml — line parse

Source: `cluster.yaml`

Line 1:
`apiVersion: k3d.io/v1alpha5`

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
`kind: Simple`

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
`  name: platform-observability-runtime`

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
``

---

Line 7:
`servers: 1`

servers:
K8s API URL

runtime:
which cluster receives manifests

dependency:
Argo cluster secret

failure:
unreachable → sync failed
---

Line 8:
`agents: 2`

agents:
key `agents`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 9:
``

---

Line 10:
`kubeAPI:`

kubeAPI:
key `kubeAPI`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`  host: "0.0.0.0"`

host:
key `host`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 12:
`  hostIP: "127.0.0.1"`

hostIP:
key `hostIP`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`  hostPort: "6550"`

hostPort:
key `hostPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 14:
``

---

Line 15:
`image: docker.io/rancher/k3s:v1.30.4-k3s1`

image:
key `image`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
``

---

Line 17:
`network: platform-observability-net`

network:
key `network`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 18:
``

---

Line 19:
`token: platform-observability-token`

token:
key `token`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 20:
``

---

Line 21:
`ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 22:
`  - port: 8080:80`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`    nodeFilters: [loadbalancer]`

nodeFilters:
key `nodeFilters`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
`  - port: 8443:443`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 25:
`    nodeFilters: [loadbalancer]`

nodeFilters:
key `nodeFilters`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`  - port: 4317:31317`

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
`    nodeFilters: [loadbalancer]`

nodeFilters:
key `nodeFilters`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
`  - port: 4318:31318`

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
`    nodeFilters: [loadbalancer]`

nodeFilters:
key `nodeFilters`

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
`registries:`

registries:
key `registries`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 32:
`  create:`

create:
key `create`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 33:
`    name: platform-observability-registry.localhost`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 34:
`    host: "0.0.0.0"`

host:
key `host`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 35:
`    hostPort: "5000"`

hostPort:
key `hostPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 36:
``

---

Line 37:
`options:`

options:
key `options`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 38:
`  k3d:`

k3d:
key `k3d`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 39:
`    wait: true`

wait:
key `wait`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 40:
`    timeout: "120s"`

timeout:
key `timeout`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
`    disableLoadbalancer: false`

disableLoadbalancer:
key `disableLoadbalancer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 42:
`    disableImageVolume: false`

disableImageVolume:
key `disableImageVolume`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 43:
`  k3s:`

k3s:
key `k3s`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
`    extraArgs:`

extraArgs:
key `extraArgs`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 45:
`      - arg: --disable=traefik`

- arg:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 46:
`        nodeFilters: [server:*]`

nodeFilters:
K8s API URL

runtime:
which cluster receives manifests

dependency:
Argo cluster secret

failure:
unreachable → sync failed
---

Line 47:
`  kubeconfig:`

kubeconfig:
key `kubeconfig`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 48:
`    updateDefaultKubeconfig: true`

updateDefaultKubeconfig:
key `updateDefaultKubeconfig`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 49:
`    switchCurrentContext: true`

switchCurrentContext:
key `switchCurrentContext`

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
`env:`

env:
key `env`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 52:
`  - envVar: K3S_KUBECONFIG_MODE=644`

- envVar:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 53:
`    nodeFilters: [server:*]`

nodeFilters:
K8s API URL

runtime:
which cluster receives manifests

dependency:
Argo cluster secret

failure:
unreachable → sync failed
---
