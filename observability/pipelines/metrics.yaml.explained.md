# metrics.yaml — line parse

Source: `metrics.yaml`

Line 1:
`receivers:`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 2:
`  otlp:`

otlp:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 3:
`    protocols:`

protocols:
key `protocols`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 4:
`      grpc: { endpoint: 0.0.0.0:4317, max_recv_msg_size_mib: 16 }`

grpc:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 5:
`      http: { endpoint: 0.0.0.0:4318 }`

http:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 6:
``

---

Line 7:
`processors:`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 8:
`  memory_limiter:`

memory_limiter:
heap guard

runtime:
drop before OOMKill

dependency:
must be first processor

failure:
OOM restart
---

Line 9:
`    check_interval: 1s`

check_interval:
key `check_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 10:
`    limit_percentage: 80`

limit_percentage:
key `limit_percentage`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`    spike_limit_percentage: 25`

spike_limit_percentage:
key `spike_limit_percentage`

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
`  k8sattributes:`

k8sattributes:
K8s API enrich

runtime:
pod/namespace labels on signals

dependency:
needs SA RBAC

failure:
missing attrs
---

Line 14:
`    auth_type: serviceAccount`

auth_type:
key `auth_type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 15:
`    passthrough: false`

passthrough:
key `passthrough`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
`    extract:`

extract:
key `extract`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
`      metadata:`

metadata:
object identity block

runtime:
name/namespace/labels/finalizers

dependency:
all controllers

failure:
duplicate name → apply conflict
---

Line 18:
`        - k8s.namespace.name`

- k8s.namespace.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 19:
`        - k8s.deployment.name`

- k8s.deployment.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
`        - k8s.pod.name`

- k8s.pod.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 21:
`        - k8s.node.name`

- k8s.node.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`      labels:`

labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 23:
`        - tag_name: app.kubernetes.io/name`

- tag_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 24:
`          key: app.kubernetes.io/name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 25:
`          from: pod`

from:
key `from`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`        - tag_name: platform.runtime/tier`

- tag_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 27:
`          key: platform.runtime/tier`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
`          from: pod`

from:
key `from`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
``

---

Line 30:
`  resource:`

resource:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 31:
`    attributes:`

attributes:
key `attributes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 32:
`      - { key: k8s.cluster.name, value: "${env:CLUSTER_NAME}", action: upsert }`

- { key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 33:
`      - { key: deployment.environment, value: "${env:DEPLOYMENT_ENVIRONMENT}", action: upsert }`

- { key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 34:
`      - { key: cloud.provider, value: "${env:CLOUD_PROVIDER}", action: upsert }`

- { key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 35:
`      - { key: cloud.region, value: "${env:CLOUD_REGION}", action: upsert }`

- { key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 36:
``

---

Line 37:
`  batch:`

batch:
export batching

runtime:
aggregate records for RPC efficiency

dependency:
before exporter

failure:
tiny batches → CPU cost
---

Line 38:
`    send_batch_size: 8192`

send_batch_size:
key `send_batch_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 39:
`    send_batch_max_size: 16384`

send_batch_max_size:
key `send_batch_max_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 40:
`    timeout: 5s`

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
``

---

Line 42:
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

Line 43:
`  otlp/backend:`

otlp/backend:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 44:
`    endpoint: ${env:BACKEND_OTLP_ENDPOINT}`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 45:
`    tls:`

tls:
key `tls`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`      insecure: ${env:BACKEND_OTLP_INSECURE}`

insecure:
key `insecure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
`    sending_queue:`

sending_queue:
key `sending_queue`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 48:
`      enabled: true`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 49:
`      num_consumers: 8`

num_consumers:
key `num_consumers`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
`      queue_size: 5000`

queue_size:
key `queue_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 51:
`    retry_on_failure:`

retry_on_failure:
key `retry_on_failure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 52:
`      enabled: true`

enabled:
key `enabled`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 53:
`      initial_interval: 5s`

initial_interval:
key `initial_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 54:
`      max_interval: 60s`

max_interval:
key `max_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 55:
`      max_elapsed_time: 600s`

max_elapsed_time:
key `max_elapsed_time`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 56:
``

---

Line 57:
`  prometheusremotewrite:`

prometheusremotewrite:
key `prometheusremotewrite`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 58:
`    endpoint: ${env:PROMETHEUS_REMOTE_WRITE_ENDPOINT}`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 59:
`    tls:`

tls:
key `tls`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 60:
`      insecure: ${env:PROMETHEUS_REMOTE_WRITE_INSECURE}`

insecure:
key `insecure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 61:
`    external_labels:`

external_labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 62:
`      cluster: ${env:CLUSTER_NAME}`

cluster:
key `cluster`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
`      environment: ${env:DEPLOYMENT_ENVIRONMENT}`

environment:
key `environment`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 64:
`    resource_to_telemetry_conversion:`

resource_to_telemetry_conversion:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 65:
`      enabled: true`

enabled:
key `enabled`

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

Line 68:
`  pipelines:`

pipelines:
per-signal routes

runtime:
traces/metrics/logs paths

dependency:
collector

failure:
signal type unrouted
---

Line 69:
`    metrics:`

metrics:
key `metrics`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 70:
`      receivers: [otlp]`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 71:
`      processors: [memory_limiter, k8sattributes, resource, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 72:
`      exporters: [otlp/backend]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 73:
`  telemetry:`

telemetry:
key `telemetry`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 74:
`    metrics:`

metrics:
key `metrics`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 75:
`      address: 0.0.0.0:8888`

address:
key `address`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
