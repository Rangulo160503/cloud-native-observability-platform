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
`  repository: otel/opentelemetry-collector-contrib`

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

Line 16:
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

Line 17:
`  internalTelemetryPort: 8888`

internalTelemetryPort:
key `internalTelemetryPort`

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
`exporters:`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 20:
`  backendAcceptor:`

backendAcceptor:
key `backendAcceptor`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 21:
`    endpoint: otlp-acceptor.platform-backend.svc.cluster.local:4317`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 22:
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

Line 23:
`  prometheus:`

prometheus:
key `prometheus`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
`    enabled: false`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 25:
`    endpoint: http://prometheus-server.platform-backend.svc.cluster.local:9090/api/v1/write`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 26:
``

---

Line 27:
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

Line 28:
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

Line 29:
`    cpu: 250m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 30:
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

Line 31:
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

Line 32:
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

Line 33:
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

Line 34:
``

---

Line 35:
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

Line 36:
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

Line 37:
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

Line 38:
`  maxReplicas: 10`

maxReplicas:
key `maxReplicas`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 39:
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

Line 40:
`  targetMemoryUtilizationPercentage: 75`

targetMemoryUtilizationPercentage:
key `targetMemoryUtilizationPercentage`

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

Line 45:
``

---

Line 46:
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

Line 47:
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

Line 48:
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

Line 49:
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

Line 50:
``

---

Line 51:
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

Line 52:
`  livenessPath: /`

livenessPath:
key `livenessPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 53:
`  readinessPath: /`

readinessPath:
key `readinessPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 54:
`  port: 13133`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 55:
``

---

Line 56:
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

Line 57:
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

Line 58:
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

Line 59:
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

Line 60:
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

Line 61:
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

Line 62:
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

Line 63:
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

Line 64:
`    - namespace: platform-backend`

- namespace:
K8s namespace

runtime:
RBAC + NetworkPolicy boundary

dependency:
scheduler + policies

failure:
missing ns → create fail or wrong scope
---

Line 65:
`      ports: [4317, 9090]`

ports:
key `ports`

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

Line 68:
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

Line 69:
`  clusterRole: true`

clusterRole:
key `clusterRole`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 70:
`  extraRules: []`

extraRules:
key `extraRules`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 71:
``

---

Line 72:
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

Line 73:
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

Line 74:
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

Line 75:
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

Line 76:
``

---

Line 77:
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

Line 78:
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

Line 79:
`  runAsUser: 10001`

runAsUser:
key `runAsUser`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 80:
`  fsGroup: 10001`

fsGroup:
key `fsGroup`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 81:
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

Line 82:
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

Line 83:
``

---

Line 84:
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

Line 85:
`  runAsUser: 10001`

runAsUser:
key `runAsUser`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 86:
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

Line 87:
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

Line 88:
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

Line 89:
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

Line 90:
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

Line 91:
``

---

Line 92:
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

Line 93:
`  platform.runtime/tier: observability`

platform.runtime/tier:
key `platform.runtime/tier`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 94:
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

Line 95:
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

Line 96:
``

---

Line 97:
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

Line 98:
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

Line 99:
``

---

Line 100:
`config: |`

config:
key `config`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 101:
`  extensions:`

extensions:
key `extensions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 102:
`    health_check:`

health_check:
key `health_check`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 103:
`      endpoint: 0.0.0.0:13133`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 104:
``

---

Line 105:
`  receivers:`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 106:
`    otlp:`

otlp:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 107:
`      protocols:`

protocols:
key `protocols`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 108:
`        grpc:`

grpc:
key `grpc`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 109:
`          endpoint: 0.0.0.0:4317`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 110:
`          max_recv_msg_size_mib: 16`

max_recv_msg_size_mib:
key `max_recv_msg_size_mib`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 111:
`        http:`

http:
key `http`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 112:
`          endpoint: 0.0.0.0:4318`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 113:
``

---

Line 114:
`  processors:`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 115:
`    memory_limiter:`

memory_limiter:
heap guard

runtime:
drop before OOMKill

dependency:
must be first processor

failure:
OOM restart
---

Line 116:
`      check_interval: 1s`

check_interval:
key `check_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 117:
`      limit_percentage: 80`

limit_percentage:
key `limit_percentage`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 118:
`      spike_limit_percentage: 25`

spike_limit_percentage:
key `spike_limit_percentage`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 119:
`    k8sattributes:`

k8sattributes:
K8s API enrich

runtime:
pod/namespace labels on signals

dependency:
needs SA RBAC

failure:
missing attrs
---

Line 120:
`      auth_type: serviceAccount`

auth_type:
key `auth_type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 121:
`      passthrough: false`

passthrough:
key `passthrough`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 122:
`      extract:`

extract:
key `extract`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 123:
`        metadata:`

metadata:
object identity block

runtime:
name/namespace/labels/finalizers

dependency:
all controllers

failure:
duplicate name → apply conflict
---

Line 124:
`          - k8s.namespace.name`

- k8s.namespace.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 125:
`          - k8s.deployment.name`

- k8s.deployment.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 126:
`          - k8s.statefulset.name`

- k8s.statefulset.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 127:
`          - k8s.daemonset.name`

- k8s.daemonset.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 128:
`          - k8s.cronjob.name`

- k8s.cronjob.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 129:
`          - k8s.job.name`

- k8s.job.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 130:
`          - k8s.node.name`

- k8s.node.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 131:
`          - k8s.pod.name`

- k8s.pod.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 132:
`          - k8s.pod.uid`

- k8s.pod.uid:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 133:
`          - k8s.pod.start_time`

- k8s.pod.start_time:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 134:
`        labels:`

labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 135:
`          - tag_name: app.kubernetes.io/name`

- tag_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 136:
`            key: app.kubernetes.io/name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 137:
`            from: pod`

from:
key `from`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 138:
`          - tag_name: platform.runtime/owner`

- tag_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 139:
`            key: platform.runtime/owner`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 140:
`            from: pod`

from:
key `from`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 141:
`      pod_association:`

pod_association:
key `pod_association`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 142:
`        - sources:`

- sources:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 143:
`            - from: resource_attribute`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 144:
`              name: k8s.pod.ip`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 145:
`        - sources:`

- sources:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 146:
`            - from: resource_attribute`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 147:
`              name: k8s.pod.uid`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 148:
`        - sources:`

- sources:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 149:
`            - from: connection`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 150:
`    resource:`

resource:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 151:
`      attributes:`

attributes:
key `attributes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 152:
`        - key: k8s.cluster.name`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 153:
`          value: ${env:CLUSTER_NAME}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 154:
`          action: upsert`

action:
key `action`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 155:
`        - key: deployment.environment`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 156:
`          value: ${env:DEPLOYMENT_ENVIRONMENT}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 157:
`          action: upsert`

action:
key `action`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 158:
`    tail_sampling:`

tail_sampling:
trace keep/drop

runtime:
decision after trace complete

dependency:
traces pipeline only

failure:
wrong order → blind policies
---

Line 159:
`      decision_wait: 10s`

decision_wait:
key `decision_wait`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 160:
`      num_traces: 50000`

num_traces:
key `num_traces`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 161:
`      expected_new_traces_per_sec: 100`

expected_new_traces_per_sec:
key `expected_new_traces_per_sec`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 162:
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

Line 163:
`        - name: errors-always`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 164:
`          type: status_code`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 165:
`          status_code:`

status_code:
key `status_code`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 166:
`            status_codes: [ERROR]`

status_codes:
key `status_codes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 167:
`        - name: slow-always`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 168:
`          type: latency`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 169:
`          latency:`

latency:
key `latency`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 170:
`            threshold_ms: 1000`

threshold_ms:
key `threshold_ms`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 171:
`        - name: probabilistic-baseline`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 172:
`          type: probabilistic`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 173:
`          probabilistic:`

probabilistic:
key `probabilistic`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 174:
`            sampling_percentage: 10`

sampling_percentage:
key `sampling_percentage`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 175:
`    batch:`

batch:
export batching

runtime:
aggregate records for RPC efficiency

dependency:
before exporter

failure:
tiny batches → CPU cost
---

Line 176:
`      send_batch_size: 8192`

send_batch_size:
key `send_batch_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 177:
`      timeout: 5s`

timeout:
key `timeout`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 178:
``

---

Line 179:
`  exporters:`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 180:
`    otlp/backend:`

otlp/backend:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 181:
`      endpoint: ${env:BACKEND_OTLP_ENDPOINT}`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 182:
`      tls:`

tls:
key `tls`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 183:
`        insecure: ${env:BACKEND_OTLP_INSECURE}`

insecure:
key `insecure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 184:
`    debug:`

debug:
key `debug`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 185:
`      verbosity: basic`

verbosity:
key `verbosity`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 186:
``

---

Line 187:
`  service:`

service:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 188:
`    extensions: [health_check]`

extensions:
key `extensions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 189:
`    pipelines:`

pipelines:
per-signal routes

runtime:
traces/metrics/logs paths

dependency:
collector

failure:
signal type unrouted
---

Line 190:
`      traces:`

traces:
key `traces`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 191:
`        receivers: [otlp]`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 192:
`        processors: [memory_limiter, k8sattributes, resource, tail_sampling, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 193:
`        exporters: [otlp/backend]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 194:
`      metrics:`

metrics:
key `metrics`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 195:
`        receivers: [otlp]`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 196:
`        processors: [memory_limiter, k8sattributes, resource, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 197:
`        exporters: [otlp/backend]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 198:
`      logs:`

logs:
key `logs`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 199:
`        receivers: [otlp]`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 200:
`        processors: [memory_limiter, k8sattributes, resource, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 201:
`        exporters: [otlp/backend]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 202:
`    telemetry:`

telemetry:
key `telemetry`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 203:
`      logs:`

logs:
key `logs`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 204:
`        level: info`

level:
key `level`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 205:
`      metrics:`

metrics:
key `metrics`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 206:
`        address: 0.0.0.0:8888`

address:
key `address`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
