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

Line 4:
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

Line 5:
`    cpu: 50m`

cpu:
key `cpu`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 6:
`    memory: 64Mi`

memory:
key `memory`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 7:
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

Line 8:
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

Line 9:
`    memory: 256Mi`

memory:
key `memory`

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

Line 12:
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

Line 13:
``

---

Line 14:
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

Line 15:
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

Line 16:
``

---

Line 17:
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

Line 18:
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

Line 19:
``

---

Line 20:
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

Line 21:
`  logLevel: debug`

logLevel:
key `logLevel`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
