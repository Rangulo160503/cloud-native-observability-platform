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
`  pprof:`

pprof:
key `pprof`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 7:
`    endpoint: 0.0.0.0:1777`

endpoint:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 8:
``

---

Line 9:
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

Line 10:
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

Line 11:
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

Line 12:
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

Line 13:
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

Line 14:
`        max_recv_msg_size_mib: 16`

max_recv_msg_size_mib:
key `max_recv_msg_size_mib`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 15:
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

Line 16:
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

Line 17:
``

---

Line 18:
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

Line 19:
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

Line 20:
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

Line 21:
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

Line 22:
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

Line 23:
``

---

Line 24:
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

Line 25:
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

Line 26:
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

Line 27:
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

Line 28:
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

Line 29:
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

Line 30:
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

Line 31:
`        - k8s.statefulset.name`

- k8s.statefulset.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 32:
`        - k8s.daemonset.name`

- k8s.daemonset.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 33:
`        - k8s.cronjob.name`

- k8s.cronjob.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 34:
`        - k8s.job.name`

- k8s.job.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 35:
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

Line 36:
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

Line 37:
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

Line 38:
`        - k8s.pod.start_time`

- k8s.pod.start_time:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 39:
`        - k8s.replicaset.name`

- k8s.replicaset.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 40:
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

Line 41:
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

Line 42:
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

Line 43:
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

Line 44:
`        - tag_name: app.kubernetes.io/version`

- tag_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 45:
`          key: app.kubernetes.io/version`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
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

Line 47:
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

Line 48:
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

Line 49:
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

Line 50:
`        - tag_name: platform.runtime/owner`

- tag_name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 51:
`          key: platform.runtime/owner`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 52:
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

Line 53:
`    pod_association:`

pod_association:
key `pod_association`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 54:
`      - sources:`

- sources:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 55:
`          - from: resource_attribute`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 56:
`            name: k8s.pod.ip`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 57:
`      - sources:`

- sources:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 58:
`          - from: resource_attribute`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 59:
`            name: k8s.pod.uid`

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
`      - sources:`

- sources:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 61:
`          - from: connection`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 62:
``

---

Line 63:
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

Line 64:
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

Line 65:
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

Line 66:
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

Line 67:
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

Line 68:
`      - key: deployment.environment`

- key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 69:
`        value: ${env:DEPLOYMENT_ENVIRONMENT}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 70:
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

Line 71:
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

Line 72:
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

Line 73:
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

Line 74:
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

Line 75:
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

Line 76:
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

Line 77:
``

---

Line 78:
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

Line 79:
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

Line 80:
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

Line 81:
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

Line 82:
``

---

Line 83:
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

Line 84:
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

Line 85:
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

Line 86:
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

Line 87:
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

Line 88:
``

---

Line 89:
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

Line 90:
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

Line 91:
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

Line 92:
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

Line 93:
``

---

Line 94:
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

Line 95:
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

Line 96:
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

Line 97:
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

Line 98:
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

Line 99:
``

---

Line 100:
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

Line 101:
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

Line 102:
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

Line 103:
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

Line 104:
`          policy_order:`

policy_order:
key `policy_order`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 105:
`            - service-tig`

- service-tig:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 106:
`            - service-oms`

- service-oms:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 107:
`            - service-rtr`

- service-rtr:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 108:
`            - service-ocp`

- service-ocp:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 109:
`            - service-irg`

- service-irg:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 110:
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

Line 111:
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

Line 112:
`              type: and`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 113:
`              and:`

and:
key `and`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 114:
`                and_sub_policy:`

and_sub_policy:
key `and_sub_policy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 115:
`                  - name: tig-name`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 116:
`                    type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 117:
`                    string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 118:
`                      key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 119:
`                      values: [telemetry-ingestion-gateway]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 120:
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

Line 121:
`              type: and`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 122:
`              and:`

and:
key `and`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 123:
`                and_sub_policy:`

and_sub_policy:
key `and_sub_policy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 124:
`                  - name: oms-name`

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
`                    type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 126:
`                    string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 127:
`                      key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 128:
`                      values: [onboarding-metadata-service]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 129:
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

Line 130:
`              type: and`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 131:
`              and:`

and:
key `and`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 132:
`                and_sub_policy:`

and_sub_policy:
key `and_sub_policy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 133:
`                  - name: rtr-name`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 134:
`                    type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 135:
`                    string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 136:
`                      key: service.name`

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
`                      values: [runtime-trace-router]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 138:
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

Line 139:
`              type: and`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 140:
`              and:`

and:
key `and`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 141:
`                and_sub_policy:`

and_sub_policy:
key `and_sub_policy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 142:
`                  - name: ocp-name`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 143:
`                    type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 144:
`                    string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 145:
`                      key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 146:
`                      values: [observability-control-plane]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 147:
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

Line 148:
`              type: and`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 149:
`              and:`

and:
key `and`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 150:
`                and_sub_policy:`

and_sub_policy:
key `and_sub_policy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 151:
`                  - name: irg-name`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 152:
`                    type: string_attribute`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 153:
`                    string_attribute:`

string_attribute:
key `string_attribute`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 154:
`                      key: service.name`

key:
key `key`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 155:
`                      values: [identity-runtime-gateway]`

values:
key `values`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 156:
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

Line 157:
`            - policy: service-tig`

- policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 158:
`              percent: 35`

percent:
key `percent`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 159:
`            - policy: service-oms`

- policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 160:
`              percent: 20`

percent:
key `percent`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 161:
`            - policy: service-rtr`

- policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 162:
`              percent: 20`

percent:
key `percent`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 163:
`            - policy: service-ocp`

- policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 164:
`              percent: 15`

percent:
key `percent`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 165:
`            - policy: service-irg`

- policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 166:
`              percent: 10`

percent:
key `percent`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 167:
``

---

Line 168:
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

Line 169:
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

Line 170:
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

Line 171:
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

Line 172:
``

---

Line 173:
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

Line 174:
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

Line 175:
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

Line 176:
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

Line 177:
``

---

Line 178:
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

Line 179:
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

Line 180:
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

Line 181:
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

Line 182:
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

Line 183:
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

Line 184:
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

Line 185:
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

Line 186:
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

Line 187:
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

Line 188:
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

Line 189:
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

Line 190:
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

Line 191:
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

Line 192:
``

---

Line 193:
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

Line 194:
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

Line 195:
`    sampling_initial: 5`

sampling_initial:
key `sampling_initial`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 196:
`    sampling_thereafter: 200`

sampling_thereafter:
key `sampling_thereafter`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 197:
``

---

Line 198:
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

Line 199:
`  extensions: [health_check, zpages, pprof]`

extensions:
key `extensions`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 200:
``

---

Line 201:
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

Line 202:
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

Line 203:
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

Line 204:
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

Line 205:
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

Line 206:
``

---

Line 207:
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

Line 208:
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

Line 209:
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

Line 210:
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

Line 211:
``

---

Line 212:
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

Line 213:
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

Line 214:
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

Line 215:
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

Line 216:
``

---

Line 217:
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

Line 218:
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

Line 219:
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

Line 220:
`      encoding: json`

encoding:
key `encoding`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 221:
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

Line 222:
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
