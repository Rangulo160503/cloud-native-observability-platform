# configmap.yaml — line parse

Source: `configmap.yaml`

Line 1:
`apiVersion: v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 2:
`kind: ConfigMap`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 3:
`metadata:`

metadata:
object identity block

runtime:
name/namespace/labels/finalizers

dependency:
all controllers

failure:
duplicate name → apply conflict
---

Line 4:
`  name: {{ include "gw.fullname" . }}-config`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 5:
`  labels:`

labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 6:
`    {{- include "gw.labels" . | nindent 4 }}`

{{- include "gw.labels" . | nindent 4 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
`data:`

data:
key `data`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 8:
`  collector-config.yaml: |`

collector-config.yaml:
key `collector-config.yaml`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 9:
`{{ .Values.config | indent 4 }}`

{{ .Values.config | indent 4 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
