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

Line 3:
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

Line 4:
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

Line 5:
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

Line 6:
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

Line 7:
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

Line 8:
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

Line 9:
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

Line 10:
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

Line 11:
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

Line 14:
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

Line 15:
`nodeSelector: {}`

nodeSelector:
key `nodeSelector`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---
