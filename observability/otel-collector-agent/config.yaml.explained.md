# config.yaml — line parse

Source: `config.yaml`

Line 1:
`extensions:`

extensions:
key `extensions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 2:
`  health_check:`

health_check:
key `health_check`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 3:
`    endpoint: 0.0.0.0:13133`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 4:
`  zpages:`

zpages:
key `zpages`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 5:
`    endpoint: 0.0.0.0:55679`

endpoint:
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

Line 8:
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

Line 9:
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

Line 10:
`      grpc:`

grpc:
key `grpc`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`        endpoint: 0.0.0.0:4317`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 12:
`        max_recv_msg_size_mib: 8`

max_recv_msg_size_mib:
key `max_recv_msg_size_mib`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`      http:`

http:
key `http`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 14:
`        endpoint: 0.0.0.0:4318`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 15:
``

---

Line 16:
`  hostmetrics:`

hostmetrics:
key `hostmetrics`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
`    collection_interval: 30s`

collection_interval:
key `collection_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 18:
`    root_path: /hostfs`

root_path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 19:
`    scrapers:`

scrapers:
key `scrapers`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 20:
`      cpu: {}`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 21:
`      memory: {}`

memory:
key `memory`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 22:
`      disk: {}`

disk:
key `disk`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 23:
`      load: {}`

load:
key `load`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
`      network: {}`

network:
key `network`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 25:
`      filesystem:`

filesystem:
key `filesystem`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`        exclude_mount_points:`

exclude_mount_points:
key `exclude_mount_points`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 27:
`          mount_points: ["/dev/*", "/proc/*", "/sys/*", "/var/lib/docker/*", "/snap/*"]`

mount_points:
key `mount_points`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
`          match_type: regexp`

match_type:
key `match_type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`        exclude_fs_types:`

exclude_fs_types:
key `exclude_fs_types`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 30:
`          fs_types: ["overlay", "tmpfs", "squashfs"]`

fs_types:
key `fs_types`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 31:
`          match_type: strict`

match_type:
key `match_type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 32:
`      paging: {}`

paging:
key `paging`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 33:
`      processes: {}`

processes:
key `processes`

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
`  kubeletstats:`

kubeletstats:
key `kubeletstats`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 36:
`    collection_interval: 30s`

collection_interval:
key `collection_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 37:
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

Line 38:
`    endpoint: ${env:K8S_NODE_NAME}:10250`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 39:
`    insecure_skip_verify: true`

insecure_skip_verify:
key `insecure_skip_verify`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 40:
`    metric_groups: [node, pod, container]`

metric_groups:
key `metric_groups`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
`    extra_metadata_labels: [container.id]`

extra_metadata_labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 42:
``

---

Line 43:
`  filelog:`

filelog:
key `filelog`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
`    include: [/var/log/pods/*/*/*.log]`

include:
key `include`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 45:
`    exclude: [/var/log/pods/*/otel-collector-*/*.log]`

exclude:
key `exclude`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`    start_at: end`

start_at:
key `start_at`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
`    include_file_path: true`

include_file_path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 48:
`    include_file_name: false`

include_file_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 49:
`    operators:`

operators:
key `operators`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
`      - type: container`

- type:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 51:
`        id: container-parser`

id:
key `id`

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

Line 54:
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

Line 55:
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

Line 56:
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

Line 57:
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

Line 58:
``

---

Line 59:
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

Line 60:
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

Line 61:
`      - key: k8s.cluster.name`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 62:
`        value: ${env:CLUSTER_NAME}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
`        action: upsert`

action:
key `action`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 64:
`      - key: k8s.node.name`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 65:
`        value: ${env:K8S_NODE_NAME}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 66:
`        action: upsert`

action:
key `action`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 67:
`      - key: cloud.provider`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 68:
`        value: ${env:CLOUD_PROVIDER}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 69:
`        action: upsert`

action:
key `action`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 70:
`      - key: cloud.region`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 71:
`        value: ${env:CLOUD_REGION}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 72:
`        action: upsert`

action:
key `action`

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

Line 75:
`    send_batch_size: 1024`

send_batch_size:
key `send_batch_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 76:
`    send_batch_max_size: 2048`

send_batch_max_size:
key `send_batch_max_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 77:
`    timeout: 1s`

timeout:
key `timeout`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 78:
``

---

Line 79:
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

Line 80:
`  otlp/gateway:`

otlp/gateway:
OTLP receiver/exporter

runtime:
gRPC/HTTP telemetry protocol

dependency:
SDK compatibility

failure:
protocol mismatch
---

Line 81:
`    endpoint: ${env:OTEL_EXPORTER_OTLP_ENDPOINT}`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 82:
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

Line 83:
`      insecure: ${env:OTEL_EXPORTER_OTLP_INSECURE}`

insecure:
key `insecure`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 84:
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

Line 85:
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

Line 86:
`      num_consumers: 4`

num_consumers:
key `num_consumers`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 87:
`      queue_size: 1000`

queue_size:
key `queue_size`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 88:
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

Line 89:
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

Line 90:
`      initial_interval: 1s`

initial_interval:
key `initial_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 91:
`      max_interval: 30s`

max_interval:
key `max_interval`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 92:
`      max_elapsed_time: 300s`

max_elapsed_time:
key `max_elapsed_time`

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

Line 95:
`  extensions: [health_check, zpages]`

extensions:
key `extensions`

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

Line 98:
`    traces:`

traces:
key `traces`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 99:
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

Line 100:
`      processors: [memory_limiter, resource, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 101:
`      exporters: [otlp/gateway]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 102:
``

---

Line 103:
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

Line 104:
`      receivers: [otlp, hostmetrics, kubeletstats]`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 105:
`      processors: [memory_limiter, resource, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 106:
`      exporters: [otlp/gateway]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 107:
``

---

Line 108:
`    logs:`

logs:
key `logs`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 109:
`      receivers: [otlp, filelog]`

receivers:
OTel ingress section

runtime:
telemetry entrypoints

dependency:
collector pipelines

failure:
no signal enters
---

Line 110:
`      processors: [memory_limiter, resource, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 111:
`      exporters: [otlp/gateway]`

exporters:
OTel egress section

runtime:
push to gateway/backend

dependency:
downstream OTLP

failure:
export fail → data loss
---

Line 112:
``

---

Line 113:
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

Line 114:
`    logs:`

logs:
key `logs`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 115:
`      level: info`

level:
key `level`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 116:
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

Line 117:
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
