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
`  repository: platform-observability-registry.localhost:5000/runtime-trace-router`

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

Line 9:
``

---

Line 10:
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

Line 11:
``

---

Line 12:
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

Line 13:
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

Line 14:
`  port: 8082`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 15:
`  adminPort: 8092`

adminPort:
key `adminPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
`  appProtocol: grpc`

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
``

---

Line 18:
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

Line 19:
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

Line 20:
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

Line 21:
``

---

Line 22:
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

Line 23:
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

Line 24:
`  audience: runtime-trace-router`

audience:
key `audience`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 25:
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

Line 26:
``

---

Line 27:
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

Line 28:
`  otelCollectorGateway:`

otelCollectorGateway:
key `otelCollectorGateway`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`    endpoint: otel-collector-gateway.platform-otel-system.svc.cluster.local:4317`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 30:
``

---

Line 31:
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

Line 32:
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

Line 33:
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

Line 34:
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

Line 35:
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

Line 36:
`    cpu: 1500m`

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
`    memory: 768Mi`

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
``

---

Line 39:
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

Line 40:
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

Line 41:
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

Line 42:
`  maxReplicas: 8`

maxReplicas:
key `maxReplicas`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 43:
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

Line 44:
``

---

Line 45:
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

Line 46:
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

Line 47:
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

Line 48:
``

---

Line 49:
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

Line 52:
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

Line 53:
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

Line 54:
``

---

Line 55:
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

Line 56:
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

Line 57:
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

Line 58:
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

Line 59:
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

Line 60:
``

---

Line 61:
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

Line 62:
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

Line 63:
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

Line 64:
`    - platform-ingestion`

- platform-ingestion:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 65:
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

Line 66:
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

Line 67:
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

Line 68:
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

Line 69:
`          app.kubernetes.io/name: otel-collector-gateway`

app.kubernetes.io/name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 70:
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

Line 71:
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

Line 72:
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

Line 73:
``

---

Line 74:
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

Line 75:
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

Line 76:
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

Line 77:
``

---

Line 78:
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

Line 79:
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

Line 80:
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

Line 81:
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

Line 82:
``

---

Line 83:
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

Line 84:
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

Line 85:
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

Line 86:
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

Line 87:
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

Line 88:
``

---

Line 89:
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

Line 90:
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

Line 91:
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

Line 92:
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

Line 93:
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

Line 94:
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

Line 95:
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

Line 96:
``

---

Line 97:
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

Line 98:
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

Line 99:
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

Line 100:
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

Line 101:
``

---

Line 102:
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

Line 103:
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

Line 104:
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

Line 105:
``

---

Line 106:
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

Line 107:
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

Line 108:
`  samplingStrategy: head-based`

samplingStrategy:
key `samplingStrategy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 109:
`  headSamplingProbability: 1.0`

headSamplingProbability:
key `headSamplingProbability`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 110:
`  maxConcurrentStreams: 256`

maxConcurrentStreams:
key `maxConcurrentStreams`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
