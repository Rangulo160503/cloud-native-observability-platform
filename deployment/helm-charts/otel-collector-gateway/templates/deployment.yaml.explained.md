# deployment.yaml — line parse

Source: `deployment.yaml`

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
`kind: Deployment`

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
`  name: {{ include "gw.fullname" . }}`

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
`  {{- if not .Values.autoscaling.enabled }}`

{{- if not .Values.autoscaling.enabled }:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 9:
`  replicas: {{ .Values.replicaCount }}`

replicas:
key `replicas`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 10:
`  {{- end }}`

{{- end }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 11:
`  revisionHistoryLimit: 5`

revisionHistoryLimit:
key `revisionHistoryLimit`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 12:
`  strategy:`

strategy:
key `strategy`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`    type: RollingUpdate`

type:
key `type`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 14:
`    rollingUpdate:`

rollingUpdate:
key `rollingUpdate`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 15:
`      maxUnavailable: 0`

maxUnavailable:
key `maxUnavailable`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 16:
`      maxSurge: 1`

maxSurge:
key `maxSurge`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 17:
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

Line 18:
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

Line 19:
`      {{- include "gw.selectorLabels" . | nindent 6 }}`

{{- include "gw.selectorLabels" . | nind:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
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

Line 21:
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
`        {{- include "gw.selectorLabels" . | nindent 8 }}`

{{- include "gw.selectorLabels" . | nind:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 24:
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

Line 25:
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

Line 26:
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

Line 27:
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

Line 28:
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

Line 29:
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

Line 30:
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

Line 31:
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

Line 32:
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

Line 33:
`      serviceAccountName: {{ include "gw.serviceAccountName" . }}`

serviceAccountName:
OTel wiring

runtime:
binds receivers/processors/exporters

dependency:
collector runtime

failure:
miswire → pipeline idle
---

Line 34:
`      automountServiceAccountToken: true`

automountServiceAccountToken:
key `automountServiceAccountToken`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 35:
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

Line 36:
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

Line 37:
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

Line 38:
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

Line 39:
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

Line 40:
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

Line 41:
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

Line 42:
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

Line 43:
`          image: {{ include "gw.image" . }}`

image:
key `image`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 44:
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

Line 45:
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

Line 46:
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

Line 47:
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

Line 48:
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

Line 49:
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

Line 50:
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

Line 51:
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

Line 54:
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

Line 57:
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

Line 58:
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

Line 59:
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

Line 60:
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

Line 61:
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

Line 62:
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

Line 63:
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

Line 64:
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

Line 65:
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

Line 66:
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

Line 67:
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

Line 68:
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

Line 69:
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

Line 70:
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

Line 71:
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

Line 72:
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

Line 73:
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

Line 74:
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

Line 75:
`            - name: DEPLOYMENT_ENVIRONMENT`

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

Line 77:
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

Line 78:
`                  fieldPath: metadata.labels['platform.runtime/env']`

fieldPath:
key `fieldPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 79:
`            - name: BACKEND_OTLP_ENDPOINT`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 80:
`              value: {{ .Values.exporters.backendAcceptor.endpoint | quote }}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 81:
`            - name: BACKEND_OTLP_INSECURE`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 82:
`              value: {{ .Values.exporters.backendAcceptor.insecure | quote }}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 83:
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

Line 84:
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

Line 85:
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

Line 86:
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

Line 87:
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

Line 88:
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

Line 89:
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

Line 90:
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

Line 91:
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

Line 92:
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

Line 93:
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

Line 94:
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

Line 95:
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

Line 96:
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

Line 97:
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

Line 98:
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

Line 99:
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

Line 100:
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

Line 101:
`            - name: tmp`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 102:
`              mountPath: /tmp`

mountPath:
key `mountPath`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 103:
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

Line 104:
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

Line 105:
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

Line 106:
`            name: {{ include "gw.fullname" . }}-config`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 107:
`        - name: tmp`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 108:
`          emptyDir: {}`

emptyDir:
key `emptyDir`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 109:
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

Line 110:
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

Line 111:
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

Line 112:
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

Line 113:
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

Line 114:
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

Line 115:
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

Line 116:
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

Line 117:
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

Line 118:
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

Line 119:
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

Line 120:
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
