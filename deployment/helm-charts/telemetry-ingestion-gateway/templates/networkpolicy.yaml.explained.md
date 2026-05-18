# networkpolicy.yaml — line parse

Source: `networkpolicy.yaml`

Line 1:
`{{- if .Values.networkPolicy.enabled -}}`

{{- if .Values.networkPolicy.enabled -}}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 2:
`apiVersion: networking.k8s.io/v1`

apiVersion:
Kubernetes/CRD schema version key

runtime:
selects API group + version for admission

dependency:
kubectl / apiserver

failure:
reject if unknown version
---

Line 3:
`kind: NetworkPolicy`

kind:
resource type

runtime:
determines controller that reconciles object

dependency:
Argo CD / K8s controllers

failure:
wrong kind → not applied
---

Line 4:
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

Line 5:
`  name: {{ include "tig.fullname" . }}`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 6:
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

Line 7:
`    {{- include "tig.labels" . | nindent 4 }}`

{{- include "tig.labels" . | nindent 4 }:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 8:
`spec:`

spec:
desired state

runtime:
controller reconciles to spec

dependency:
Argo / kube-controller

failure:
drift until selfHeal
---

Line 9:
`  podSelector:`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 10:
`    matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 11:
`      {{- include "tig.selectorLabels" . | nindent 6 }}`

{{- include "tig.selectorLabels" . | nin:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 12:
`  policyTypes: [Ingress, Egress]`

policyTypes:
NP directions

runtime:
Ingress and/or Egress rules

dependency:
CNI enforcement

failure:
default deny if only deny policy
---

Line 13:
`  ingress:`

ingress:
inbound allow rules

runtime:
who can connect to pods

dependency:
CNI

failure:
blocked → gateway unreachable
---

Line 14:
`    {{- range .Values.networkPolicy.ingressFromNamespaces }}`

{{- range .Values.networkPolicy.ingressF:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 15:
`    - from:`

- from:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 16:
`        - namespaceSelector:`

- namespaceSelector:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 17:
`            matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 18:
`              kubernetes.io/metadata.name: {{ . }}`

kubernetes.io/metadata.name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 19:
`      ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 20:
`        - port: {{ $.Values.service.port }}`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 21:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 22:
`        - port: {{ $.Values.service.otlpGrpcPort }}`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 24:
`        - port: {{ $.Values.service.otlpHttpPort }}`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 25:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 26:
`    {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 27:
`  egress:`

egress:
outbound allow rules

runtime:
permitted destinations/ports

dependency:
CNI

failure:
blocked → OTLP/DNS fail
---

Line 28:
`    - to:`

- to:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 29:
`        - namespaceSelector:`

- namespaceSelector:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 30:
`            matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 31:
`              kubernetes.io/metadata.name: kube-system`

kubernetes.io/metadata.name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 32:
`      ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 33:
`        - port: 53`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 34:
`          protocol: UDP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 35:
`        - port: 53`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 36:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 37:
`    {{- range .Values.networkPolicy.egressTo }}`

{{- range .Values.networkPolicy.egressTo:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 38:
`    - to:`

- to:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 39:
`        - namespaceSelector:`

- namespaceSelector:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 40:
`            matchLabels:`

matchLabels:
key `matchLabels`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 41:
`              kubernetes.io/metadata.name: {{ .namespace }}`

kubernetes.io/metadata.name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 42:
`          {{- with .podSelector }}`

{{- with .podSelector }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 43:
`          podSelector:`

podSelector:
NP pod filter

runtime:
{} = all pods in namespace

dependency:
CNI

failure:
wrong selector → rule ignored
---

Line 44:
`            {{- toYaml . | nindent 12 }}`

{{- toYaml . | nindent 12 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 45:
`          {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 46:
`      ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
`        {{- range .ports }}`

{{- range .ports }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 48:
`        - port: {{ . }}`

- port:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 49:
`          protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
`        {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 51:
`    {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 52:
`{{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
