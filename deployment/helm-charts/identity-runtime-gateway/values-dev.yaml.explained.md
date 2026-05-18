# values-dev.yaml — line parse

Source: `values-dev.yaml`

Line 1:
`replicaCount: 1`

replicaCount:
key `replicaCount`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 2:
``

---

Line 3:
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

Line 4:
`  args: [start-dev, --import-realm]`

args:
key `args`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 5:
``

---

Line 6:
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

Line 7:
`  vendor: dev-mem`

vendor:
key `vendor`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 8:
`  secretName: ""`

secretName:
key `secretName`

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

Line 11:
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

Line 12:
`    cpu: 200m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`    memory: 384Mi`

memory:
key `memory`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 14:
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

Line 15:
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

Line 16:
`    memory: 1Gi`

memory:
key `memory`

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

Line 19:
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

Line 20:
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

Line 21:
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

Line 22:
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

Line 23:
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

Line 24:
``

---

Line 25:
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

Line 26:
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

Line 27:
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

Line 28:
``

---

Line 29:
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

Line 30:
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

Line 31:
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

Line 32:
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

Line 33:
`    value: debug`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 34:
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

Line 35:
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

Line 36:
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

Line 37:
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

Line 38:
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

Line 39:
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

Line 40:
`  - name: KEYCLOAK_ADMIN`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 41:
`    value: admin`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 42:
`  - name: KEYCLOAK_ADMIN_PASSWORD`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 43:
`    value: admin`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
