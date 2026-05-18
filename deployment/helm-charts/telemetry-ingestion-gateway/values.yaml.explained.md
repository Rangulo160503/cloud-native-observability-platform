# values.yaml — line parse

Source: `values.yaml`

Line 1:
`nameOverride: ""`

nameOverride:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 2:
`fullnameOverride: ""`

fullnameOverride:
key `fullnameOverride`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 3:
``

---

Line 4:
`image:`

image:
key `image`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 5:
`  repository: platform-observability-registry.localhost:5000/telemetry-ingestion-gateway`

repository:
key `repository`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 6:
`  tag: ""`

tag:
key `tag`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 7:
`  pullPolicy: IfNotPresent`

pullPolicy:
key `pullPolicy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 8:
``

---

Line 9:
`imagePullSecrets: []`

imagePullSecrets:
key `imagePullSecrets`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 10:
``

---

Line 11:
`replicaCount: 2`

replicaCount:
key `replicaCount`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 12:
``

---

Line 13:
`service:`

service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 14:
`  type: ClusterIP`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 15:
`  port: 8080`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
`  appProtocol: http`

appProtocol:
key `appProtocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
`  otlpGrpcPort: 4317`

otlpGrpcPort:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 18:
`  otlpHttpPort: 4318`

otlpHttpPort:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 19:
``

---

Line 20:
`otlp:`

otlp:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 21:
`  exporterEndpoint: opentelemetry-collector-agent.platform-otel-system.svc.cluster.local:4317`

exporterEndpoint:
key `exporterEndpoint`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 22:
`  insecure: true`

insecure:
key `insecure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 23:
``

---

Line 24:
`identity:`

identity:
key `identity`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 25:
`  issuer: http://identity-runtime-gateway.platform-identity.svc.cluster.local:8084/realms/platform-runtime`

issuer:
key `issuer`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`  audience: telemetry-ingestion-gateway`

audience:
key `audience`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 27:
`  jwksPath: /protocol/openid-connect/certs`

jwksPath:
key `jwksPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
``

---

Line 29:
`downstream:`

downstream:
key `downstream`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 30:
`  runtimeTraceRouter:`

runtimeTraceRouter:
key `runtimeTraceRouter`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 31:
`    endpoint: runtime-trace-router.platform-runtime.svc.cluster.local:8082`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 32:
`    insecure: true`

insecure:
key `insecure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 33:
``

---

Line 34:
`resources:`

resources:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 35:
`  requests:`

requests:
key `requests`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 36:
`    cpu: 100m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 37:
`    memory: 128Mi`

memory:
key `memory`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 38:
`  limits:`

limits:
key `limits`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 39:
`    cpu: 1000m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 40:
`    memory: 512Mi`

memory:
key `memory`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
``

---

Line 42:
`autoscaling:`

autoscaling:
key `autoscaling`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 43:
`  enabled: false`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
`  minReplicas: 2`

minReplicas:
key `minReplicas`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 45:
`  maxReplicas: 6`

maxReplicas:
key `maxReplicas`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`  targetCPUUtilizationPercentage: 70`

targetCPUUtilizationPercentage:
key `targetCPUUtilizationPercentage`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
`  targetMemoryUtilizationPercentage: 80`

targetMemoryUtilizationPercentage:
key `targetMemoryUtilizationPercentage`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 48:
``

---

Line 49:
`podDisruptionBudget:`

podDisruptionBudget:
key `podDisruptionBudget`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
`  enabled: false`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 51:
`  minAvailable: 1`

minAvailable:
key `minAvailable`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 52:
``

---

Line 53:
`serviceMonitor:`

serviceMonitor:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 54:
`  enabled: false`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 55:
`  interval: 30s`

interval:
key `interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 56:
`  scrapeTimeout: 10s`

scrapeTimeout:
key `scrapeTimeout`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 57:
`  path: /metrics`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 58:
``

---

Line 59:
`probes:`

probes:
key `probes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 60:
`  livenessPath: /livez`

livenessPath:
key `livenessPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 61:
`  readinessPath: /readyz`

readinessPath:
key `readinessPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 62:
`  startupPath: /readyz`

startupPath:
key `startupPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
`  initialDelaySeconds: 5`

initialDelaySeconds:
key `initialDelaySeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 64:
`  periodSeconds: 10`

periodSeconds:
key `periodSeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 65:
``

---

Line 66:
`networkPolicy:`

networkPolicy:
key `networkPolicy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 67:
`  enabled: true`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 68:
`  ingressFromNamespaces:`

ingressFromNamespaces:
inbound allow rules

runtime:
who can connect to pods

dependency:
CNI

failure:
blocked → gateway unreachable
---

Line 69:
`    - platform-runtime`

- platform-runtime:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 70:
`    - platform-observability`

- platform-observability:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 71:
`  egressTo:`

egressTo:
outbound allow rules

runtime:
permitted destinations/ports

dependency:
CNI

failure:
blocked → OTLP/DNS fail
---

Line 72:
`    - namespace: platform-otel-system`

- namespace:
K8s namespace

runtime:
RBAC + NetworkPolicy boundary

dependency:
scheduler + policies

failure:
missing ns → create fail or wrong scope
---

Line 73:
`      podSelector:`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 74:
`        matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 75:
`          app.kubernetes.io/name: otel-collector-agent`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 76:
`      ports: [4317]`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 77:
`    - namespace: platform-identity`

- namespace:
K8s namespace

runtime:
RBAC + NetworkPolicy boundary

dependency:
scheduler + policies

failure:
missing ns → create fail or wrong scope
---

Line 78:
`      ports: [8084]`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 79:
`    - namespace: platform-runtime`

- namespace:
K8s namespace

runtime:
RBAC + NetworkPolicy boundary

dependency:
scheduler + policies

failure:
missing ns → create fail or wrong scope
---

Line 80:
`      podSelector:`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 81:
`        matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 82:
`          app.kubernetes.io/name: runtime-trace-router`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 83:
`      ports: [8082]`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 84:
``

---

Line 85:
`rbac:`

rbac:
key `rbac`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 86:
`  create: true`

create:
key `create`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 87:
`  rules: []`

rules:
key `rules`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 88:
``

---

Line 89:
`serviceAccount:`

serviceAccount:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 90:
`  create: true`

create:
key `create`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 91:
`  name: ""`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 92:
`  annotations: {}`

annotations:
key `annotations`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 93:
``

---

Line 94:
`podSecurityContext:`

podSecurityContext:
key `podSecurityContext`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 95:
`  runAsNonRoot: true`

runAsNonRoot:
key `runAsNonRoot`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 96:
`  fsGroup: 65532`

fsGroup:
key `fsGroup`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 97:
`  seccompProfile:`

seccompProfile:
key `seccompProfile`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 98:
`    type: RuntimeDefault`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 99:
``

---

Line 100:
`securityContext:`

securityContext:
key `securityContext`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 101:
`  runAsUser: 65532`

runAsUser:
key `runAsUser`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 102:
`  runAsNonRoot: true`

runAsNonRoot:
key `runAsNonRoot`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 103:
`  allowPrivilegeEscalation: false`

allowPrivilegeEscalation:
key `allowPrivilegeEscalation`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 104:
`  readOnlyRootFilesystem: true`

readOnlyRootFilesystem:
key `readOnlyRootFilesystem`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 105:
`  capabilities:`

capabilities:
key `capabilities`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 106:
`    drop: [ALL]`

drop:
key `drop`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 107:
``

---

Line 108:
`nodeSelector:`

nodeSelector:
key `nodeSelector`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 109:
`  platform.runtime/tier: platform`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 110:
`tolerations: []`

tolerations:
key `tolerations`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 111:
`affinity: {}`

affinity:
key `affinity`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 112:
``

---

Line 113:
`extraEnv: []`

extraEnv:
key `extraEnv`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 114:
`podLabels: {}`

podLabels:
key `podLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 115:
`podAnnotations: {}`

podAnnotations:
key `podAnnotations`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 116:
``

---

Line 117:
`config:`

config:
key `config`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 118:
`  logLevel: info`

logLevel:
key `logLevel`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 119:
`  maxRequestSizeBytes: 4194304`

maxRequestSizeBytes:
key `maxRequestSizeBytes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 120:
`  acceptedProtocols:`

acceptedProtocols:
key `acceptedProtocols`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 121:
`    - otlp_grpc`

- otlp_grpc:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 122:
`    - otlp_http`

- otlp_http:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 123:
`  tenantHeader: x-tenant-id`

tenantHeader:
key `tenantHeader`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
