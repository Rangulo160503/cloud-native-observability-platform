# traces.yaml — line parse

Source: `traces.yaml`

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
`        - k8s.pod.uid`

- k8s.pod.uid:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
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

Line 23:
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

Line 24:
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

Line 25:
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

Line 26:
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

Line 27:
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

Line 28:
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

Line 29:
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

Line 30:
``

---

Line 31:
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

Line 32:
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

Line 33:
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

Line 34:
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

Line 35:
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

Line 36:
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

Line 37:
``

---

Line 38:
`  tail_sampling:`

tail_sampling:
trace keep/drop

runtime:
decision after trace complete

dependency:
traces pipeline only

failure:
wrong order → blind policies
---

Line 39:
`    decision_wait: 10s`

decision_wait:
key `decision_wait`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 40:
`    num_traces: 100000`

num_traces:
key `num_traces`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
`    expected_new_traces_per_sec: 200`

expected_new_traces_per_sec:
key `expected_new_traces_per_sec`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 42:
`    policies:`

policies:
key `policies`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 43:
`      - name: errors-always`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 44:
`        type: status_code`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 45:
`        status_code:`

status_code:
key `status_code`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`          status_codes: [ERROR]`

status_codes:
key `status_codes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
``

---

Line 48:
`      - name: slow-always`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 49:
`        type: latency`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
`        latency:`

latency:
key `latency`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 51:
`          threshold_ms: 1000`

threshold_ms:
key `threshold_ms`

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
`      - name: synthetic-always`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 54:
`        type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 55:
`        string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 56:
`          key: platform.runtime/synthetic`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 57:
`          values: ["true"]`

values:
key `values`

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
`      - name: per-service-rate-limit`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 60:
`        type: composite`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 61:
`        composite:`

composite:
key `composite`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 62:
`          max_total_spans_per_second: 1000`

max_total_spans_per_second:
key `max_total_spans_per_second`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
`          policy_order: [service-tig, service-oms, service-rtr, service-ocp, service-irg]`

policy_order:
key `policy_order`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 64:
`          composite_sub_policy:`

composite_sub_policy:
key `composite_sub_policy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 65:
`            - name: service-tig`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 66:
`              type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 67:
`              string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 68:
`                key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 69:
`                values: [telemetry-ingestion-gateway]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 70:
`            - name: service-oms`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 71:
`              type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 72:
`              string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 73:
`                key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 74:
`                values: [onboarding-metadata-service]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 75:
`            - name: service-rtr`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 76:
`              type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 77:
`              string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 78:
`                key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 79:
`                values: [runtime-trace-router]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 80:
`            - name: service-ocp`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 81:
`              type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 82:
`              string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 83:
`                key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 84:
`                values: [observability-control-plane]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 85:
`            - name: service-irg`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 86:
`              type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 87:
`              string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 88:
`                key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 89:
`                values: [identity-runtime-gateway]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 90:
`          rate_allocation:`

rate_allocation:
key `rate_allocation`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 91:
`            - { policy: service-tig, percent: 35 }`

- { policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 92:
`            - { policy: service-oms, percent: 20 }`

- { policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 93:
`            - { policy: service-rtr, percent: 20 }`

- { policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 94:
`            - { policy: service-ocp, percent: 15 }`

- { policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 95:
`            - { policy: service-irg, percent: 10 }`

- { policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 96:
``

---

Line 97:
`      - name: probabilistic-baseline`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 98:
`        type: probabilistic`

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
`        probabilistic:`

probabilistic:
key `probabilistic`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 100:
`          sampling_percentage: 5`

sampling_percentage:
key `sampling_percentage`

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

Line 103:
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

Line 104:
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

Line 105:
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

Line 106:
``

---

Line 107:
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

Line 108:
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

Line 109:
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

Line 110:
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

Line 111:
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

Line 112:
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

Line 113:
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

Line 114:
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

Line 115:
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

Line 116:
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

Line 117:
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

Line 118:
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

Line 119:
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

Line 120:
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

Line 121:
`  debug:`

debug:
key `debug`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 122:
`    verbosity: basic`

verbosity:
key `verbosity`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 123:
``

---

Line 124:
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

Line 125:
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

Line 126:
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

Line 127:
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

Line 128:
`      processors: [memory_limiter, k8sattributes, resource, tail_sampling, batch]`

processors:
OTel mutation stage

runtime:
limit/enrich/sample/batch

dependency:
ordered pipeline list

failure:
wrong order → bad sampling
---

Line 129:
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

Line 130:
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

Line 131:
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

Line 132:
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
