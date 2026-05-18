# daemonset.yaml — line parse

Source: `daemonset.yaml`

Line 1:
`apiVersion: apps/v1`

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
`kind: DaemonSet`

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
`  name: {{ include "agent.fullname" . }}`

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
`    {{- include "agent.labels" . | nindent 4 }}`

{{- include "agent.labels" . | nindent 4:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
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

Line 8:
`  selector:`

selector:
key `selector`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 9:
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

Line 10:
`      {{- include "agent.selectorLabels" . | nindent 6 }}`

{{- include "agent.selectorLabels" . | n:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 11:
`  updateStrategy:`

updateStrategy:
key `updateStrategy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 12:
`    {{- toYaml .Values.updateStrategy | nindent 4 }}`

{{- toYaml .Values.updateStrategy | nind:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 13:
`  template:`

template:
Application blueprint

runtime:
Go template per generator row

dependency:
ApplicationSet

failure:
render error → no app
---

Line 14:
`    metadata:`

metadata:
object identity block

runtime:
name/namespace/labels/finalizers

dependency:
all controllers

failure:
duplicate name → apply conflict
---

Line 15:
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

Line 16:
`        {{- include "agent.selectorLabels" . | nindent 8 }}`

{{- include "agent.selectorLabels" . | n:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 17:
`        {{- with .Values.podLabels }}`

{{- with .Values.podLabels }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 18:
`        {{- toYaml . | nindent 8 }}`

{{- toYaml . | nindent 8 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 19:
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

Line 20:
`      annotations:`

annotations:
key `annotations`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 21:
`        checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}`

checksum/config:
key `checksum/config`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 22:
`        {{- with .Values.podAnnotations }}`

{{- with .Values.podAnnotations }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`        {{- toYaml . | nindent 8 }}`

{{- toYaml . | nindent 8 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 24:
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

Line 25:
`    spec:`

spec:
desired state

runtime:
controller reconciles to spec

dependency:
Argo / kube-controller

failure:
drift until selfHeal
---

Line 26:
`      serviceAccountName: {{ include "agent.serviceAccountName" . }}`

serviceAccountName:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 27:
`      hostNetwork: {{ .Values.hostNetwork }}`

hostNetwork:
key `hostNetwork`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 28:
`      dnsPolicy: {{ if .Values.hostNetwork }}ClusterFirstWithHostNet{{ else }}ClusterFirst{{ end }}`

dnsPolicy:
key `dnsPolicy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
`      {{- with .Values.imagePullSecrets }}`

{{- with .Values.imagePullSecrets }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 30:
`      imagePullSecrets:`

imagePullSecrets:
key `imagePullSecrets`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 31:
`        {{- toYaml . | nindent 8 }}`

{{- toYaml . | nindent 8 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 32:
`      {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 33:
`      securityContext:`

securityContext:
key `securityContext`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 34:
`        {{- toYaml .Values.podSecurityContext | nindent 8 }}`

{{- toYaml .Values.podSecurityContext | :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 35:
`      containers:`

containers:
key `containers`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 36:
`        - name: otel-collector`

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
`          image: {{ include "agent.image" . }}`

image:
key `image`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 38:
`          imagePullPolicy: {{ .Values.image.pullPolicy }}`

imagePullPolicy:
key `imagePullPolicy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 39:
`          securityContext:`

securityContext:
key `securityContext`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 40:
`            {{- toYaml .Values.securityContext | nindent 12 }}`

{{- toYaml .Values.securityContext | nin:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 41:
`          args:`

args:
key `args`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 42:
`            - --config=/conf/collector-config.yaml`

- --config=/conf/collector-config.yaml:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 43:
`          ports:`

ports:
key `ports`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
`            - name: otlp-grpc`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 45:
`              containerPort: 4317`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 46:
`              protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 47:
`            - name: otlp-http`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 48:
`              containerPort: 4318`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 49:
`              protocol: TCP`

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
`            - name: internal-tel`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 51:
`              containerPort: 8888`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 52:
`              protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 53:
`            - name: health`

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
`              containerPort: {{ .Values.probes.port }}`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 55:
`              protocol: TCP`

protocol:
key `protocol`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 56:
`          env:`

env:
key `env`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 57:
`            - name: K8S_NODE_NAME`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 58:
`              valueFrom:`

valueFrom:
key `valueFrom`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 59:
`                fieldRef:`

fieldRef:
key `fieldRef`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 60:
`                  fieldPath: spec.nodeName`

fieldPath:
key `fieldPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 61:
`            - name: K8S_POD_NAME`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 62:
`              valueFrom:`

valueFrom:
key `valueFrom`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
`                fieldRef:`

fieldRef:
key `fieldRef`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 64:
`                  fieldPath: metadata.name`

fieldPath:
key `fieldPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 65:
`            - name: CLUSTER_NAME`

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
`              valueFrom:`

valueFrom:
key `valueFrom`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 67:
`                fieldRef:`

fieldRef:
key `fieldRef`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 68:
`                  fieldPath: metadata.annotations['platform.runtime/cluster-identifier']`

fieldPath:
key `fieldPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 69:
`            - name: OTEL_EXPORTER_OTLP_ENDPOINT`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 70:
`              value: {{ .Values.exporter.endpoint | quote }}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 71:
`            - name: OTEL_EXPORTER_OTLP_INSECURE`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 72:
`              value: {{ .Values.exporter.insecure | quote }}`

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
`          livenessProbe:`

livenessProbe:
key `livenessProbe`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 74:
`            httpGet:`

httpGet:
key `httpGet`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 75:
`              path: {{ .Values.probes.livenessPath }}`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 76:
`              port: health`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 77:
`            initialDelaySeconds: 10`

initialDelaySeconds:
key `initialDelaySeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 78:
`            periodSeconds: 30`

periodSeconds:
key `periodSeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 79:
`          readinessProbe:`

readinessProbe:
key `readinessProbe`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 80:
`            httpGet:`

httpGet:
key `httpGet`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 81:
`              path: {{ .Values.probes.readinessPath }}`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 82:
`              port: health`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 83:
`            initialDelaySeconds: 5`

initialDelaySeconds:
key `initialDelaySeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 84:
`            periodSeconds: 10`

periodSeconds:
key `periodSeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 85:
`          resources:`

resources:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 86:
`            {{- toYaml .Values.resources | nindent 12 }}`

{{- toYaml .Values.resources | nindent 1:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 87:
`          volumeMounts:`

volumeMounts:
key `volumeMounts`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 88:
`            - name: config`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 89:
`              mountPath: /conf`

mountPath:
key `mountPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 90:
`              readOnly: true`

readOnly:
key `readOnly`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 91:
`            {{- if .Values.hostPaths.varLog.enabled }}`

{{- if .Values.hostPaths.varLog.enabled :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 92:
`            - name: varlog`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 93:
`              mountPath: /var/log`

mountPath:
key `mountPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 94:
`              readOnly: true`

readOnly:
key `readOnly`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 95:
`            {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 96:
`            {{- if .Values.hostPaths.varLibDockerContainers.enabled }}`

{{- if .Values.hostPaths.varLibDockerCon:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 97:
`            - name: varlibdockercontainers`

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
`              mountPath: /var/lib/docker/containers`

mountPath:
key `mountPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 99:
`              readOnly: true`

readOnly:
key `readOnly`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 100:
`            {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 101:
`            {{- if .Values.hostPaths.hostFs.enabled }}`

{{- if .Values.hostPaths.hostFs.enabled :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 102:
`            - name: hostfs`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 103:
`              mountPath: /hostfs`

mountPath:
key `mountPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 104:
`              readOnly: true`

readOnly:
key `readOnly`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 105:
`              mountPropagation: HostToContainer`

mountPropagation:
key `mountPropagation`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 106:
`            {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 107:
`      volumes:`

volumes:
key `volumes`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 108:
`        - name: config`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 109:
`          configMap:`

configMap:
key `configMap`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 110:
`            name: {{ include "agent.fullname" . }}-config`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 111:
`        {{- if .Values.hostPaths.varLog.enabled }}`

{{- if .Values.hostPaths.varLog.enabled :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 112:
`        - name: varlog`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 113:
`          hostPath:`

hostPath:
key `hostPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 114:
`            path: {{ .Values.hostPaths.varLog.path }}`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 115:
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

Line 116:
`        {{- if .Values.hostPaths.varLibDockerContainers.enabled }}`

{{- if .Values.hostPaths.varLibDockerCon:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 117:
`        - name: varlibdockercontainers`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 118:
`          hostPath:`

hostPath:
key `hostPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 119:
`            path: {{ .Values.hostPaths.varLibDockerContainers.path }}`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 120:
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

Line 121:
`        {{- if .Values.hostPaths.hostFs.enabled }}`

{{- if .Values.hostPaths.hostFs.enabled :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 122:
`        - name: hostfs`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 123:
`          hostPath:`

hostPath:
key `hostPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 124:
`            path: {{ .Values.hostPaths.hostFs.path }}`

path:
directory in repo

runtime:
manifest root for sync

dependency:
Helm/kustomize render

failure:
wrong path → empty sync
---

Line 125:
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

Line 126:
`      {{- with .Values.tolerations }}`

{{- with .Values.tolerations }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 127:
`      tolerations:`

tolerations:
key `tolerations`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 128:
`        {{- toYaml . | nindent 8 }}`

{{- toYaml . | nindent 8 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 129:
`      {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 130:
`      {{- with .Values.nodeSelector }}`

{{- with .Values.nodeSelector }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 131:
`      nodeSelector:`

nodeSelector:
key `nodeSelector`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 132:
`        {{- toYaml . | nindent 8 }}`

{{- toYaml . | nindent 8 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 133:
`      {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 134:
`      {{- with .Values.affinity }}`

{{- with .Values.affinity }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 135:
`      affinity:`

affinity:
key `affinity`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 136:
`        {{- toYaml . | nindent 8 }}`

{{- toYaml . | nindent 8 }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 137:
`      {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
