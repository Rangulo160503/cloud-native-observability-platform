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
`  repository: quay.io/keycloak/keycloak`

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
`command:`

command:
key `command`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`  args: [start, --import-realm]`

args:
key `args`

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

Line 16:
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

Line 17:
`  httpPort: 8084`

httpPort:
key `httpPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 18:
`  managementPort: 9000`

managementPort:
key `managementPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 19:
``

---

Line 20:
`hostname:`

hostname:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 21:
`  value: identity-runtime-gateway.platform-identity.svc.cluster.local`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 22:
`  strict: false`

strict:
key `strict`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 23:
`  strictBackchannel: false`

strictBackchannel:
key `strictBackchannel`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
``

---

Line 25:
`db:`

db:
key `db`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`  vendor: postgres`

vendor:
key `vendor`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 27:
`  secretName: identity-runtime-gateway-db`

secretName:
key `secretName`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
`  secretKeyHost: host`

secretKeyHost:
key `secretKeyHost`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`  secretKeyDatabase: database`

secretKeyDatabase:
key `secretKeyDatabase`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 30:
`  secretKeyUsername: username`

secretKeyUsername:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 31:
`  secretKeyPassword: password`

secretKeyPassword:
key `secretKeyPassword`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 32:
``

---

Line 33:
`admin:`

admin:
key `admin`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 34:
`  secretName: identity-runtime-gateway-admin`

secretName:
key `secretName`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 35:
`  secretKeyUsername: username`

secretKeyUsername:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 36:
`  secretKeyPassword: password`

secretKeyPassword:
key `secretKeyPassword`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 37:
``

---

Line 38:
`realmImport:`

realmImport:
key `realmImport`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 39:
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

Line 40:
`  configMapName: ""`

configMapName:
key `configMapName`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
`  files:`

files:
key `files`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 42:
`    platform-runtime.json: |`

platform-runtime.json:
key `platform-runtime.json`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 43:
`      {`

{:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 44:
`        "realm": "platform-runtime",`

"realm":
key `"realm"`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 45:
`        "enabled": true,`

"enabled":
key `"enabled"`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`        "displayName": "Platform Runtime"`

"displayName":
key `"displayName"`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
`      }`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 48:
``

---

Line 49:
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

Line 50:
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

Line 51:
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

Line 52:
``

---

Line 53:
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

Line 54:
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

Line 55:
`    cpu: 500m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 56:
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

Line 57:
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

Line 58:
`    cpu: 2000m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 59:
`    memory: 2Gi`

memory:
key `memory`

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

Line 62:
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

Line 63:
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

Line 64:
`  maxReplicas: 4`

maxReplicas:
key `maxReplicas`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 65:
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

Line 66:
``

---

Line 67:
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

Line 68:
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

Line 69:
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

Line 70:
``

---

Line 71:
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

Line 72:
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

Line 73:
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

Line 74:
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

Line 75:
`  port: management`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 76:
``

---

Line 77:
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

Line 78:
`  livenessPath: /health/live`

livenessPath:
key `livenessPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 79:
`  readinessPath: /health/ready`

readinessPath:
key `readinessPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 80:
`  startupPath: /health/started`

startupPath:
key `startupPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 81:
`  startupFailureThreshold: 30`

startupFailureThreshold:
key `startupFailureThreshold`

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

Line 84:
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

Line 85:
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

Line 86:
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

Line 87:
`    - platform-onboarding`

- platform-onboarding:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 88:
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

Line 89:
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

Line 90:
`    - platform-otel-system`

- platform-otel-system:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 91:
`    - platform-backend`

- platform-backend:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 92:
`  egressTo: []`

egressTo:
outbound allow rules

runtime:
permitted destinations/ports

dependency:
CNI

failure:
blocked → OTLP/DNS fail
---

Line 93:
``

---

Line 94:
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

Line 95:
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

Line 96:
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

Line 97:
``

---

Line 98:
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

Line 99:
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

Line 100:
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

Line 101:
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

Line 102:
``

---

Line 103:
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

Line 104:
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

Line 105:
`  runAsUser: 1000`

runAsUser:
key `runAsUser`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 106:
`  fsGroup: 1000`

fsGroup:
key `fsGroup`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 107:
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

Line 108:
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

Line 109:
``

---

Line 110:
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

Line 111:
`  runAsUser: 1000`

runAsUser:
key `runAsUser`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 112:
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

Line 113:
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

Line 114:
`  readOnlyRootFilesystem: false`

readOnlyRootFilesystem:
key `readOnlyRootFilesystem`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 115:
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

Line 116:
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

Line 117:
``

---

Line 118:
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

Line 119:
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

Line 120:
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

Line 121:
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

Line 122:
``

---

Line 123:
`extraEnv:`

extraEnv:
key `extraEnv`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 124:
`  - name: KC_LOG`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 125:
`    value: console`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 126:
`  - name: KC_LOG_LEVEL`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 127:
`    value: info`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 128:
`  - name: KC_HEALTH_ENABLED`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 129:
`    value: "true"`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 130:
`  - name: KC_METRICS_ENABLED`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 131:
`    value: "true"`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 132:
`  - name: KC_HTTP_ENABLED`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 133:
`    value: "true"`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 134:
`  - name: KC_PROXY`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 135:
`    value: edge`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 136:
``

---

Line 137:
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

Line 138:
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
