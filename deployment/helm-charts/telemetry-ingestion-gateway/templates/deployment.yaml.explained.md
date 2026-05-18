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
`        {{- include "tig.selectorLabels" . | nindent 8 }}`

{{- include "tig.selectorLabels" . | nin:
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
`      serviceAccountName: {{ include "tig.serviceAccountName" . }}`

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
`        - name: {{ .Chart.Name }}`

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
`          image: {{ include "tig.image" . }}`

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

Line 48:
`            - name: http`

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
`              containerPort: {{ .Values.service.port }}`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 50:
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

Line 51:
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

Line 52:
`              containerPort: {{ .Values.service.otlpGrpcPort }}`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 53:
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

Line 54:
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

Line 55:
`              containerPort: {{ .Values.service.otlpHttpPort }}`

containerPort:
key `containerPort`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 56:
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

Line 57:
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

Line 58:
`            - name: SERVICE_NAME`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 59:
`              value: telemetry-ingestion-gateway`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 60:
`            - name: SERVICE_NAMESPACE`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 61:
`              value: {{ .Release.Namespace }}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 62:
`            - name: SERVICE_VERSION`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 63:
`              value: {{ .Chart.AppVersion }}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 64:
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

Line 65:
`              value: {{ .Values.config.logLevel | quote }}`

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

Line 67:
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

Line 68:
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

Line 69:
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

Line 70:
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

Line 71:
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

Line 72:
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

Line 73:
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

Line 74:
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

Line 75:
`              value: {{ .Values.otlp.exporterEndpoint | quote }}`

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

Line 77:
`              value: {{ .Values.otlp.insecure | quote }}`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 78:
`            - name: OTEL_SERVICE_NAME`

- name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 79:
`              value: telemetry-ingestion-gateway`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 80:
`            - name: OTEL_RESOURCE_ATTRIBUTES`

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
`              value: "service.namespace={{ .Release.Namespace }},service.version={{ .Chart.AppVersion }}"`

value:
key `value`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 82:
`            {{- with .Values.extraEnv }}`

{{- with .Values.extraEnv }}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 83:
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

Line 84:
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

Line 85:
`          envFrom:`

envFrom:
key `envFrom`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 86:
`            - configMapRef:`

- configMapRef:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 87:
`                name: {{ include "tig.fullname" . }}-config`

name:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 88:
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

Line 89:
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

Line 90:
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

Line 91:
`              port: http`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 92:
`            initialDelaySeconds: {{ .Values.probes.initialDelaySeconds }}`

initialDelaySeconds:
key `initialDelaySeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 93:
`            periodSeconds: {{ .Values.probes.periodSeconds }}`

periodSeconds:
key `periodSeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 94:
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

Line 95:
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

Line 96:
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

Line 97:
`              port: http`

port:
key `port`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 98:
`            initialDelaySeconds: {{ .Values.probes.initialDelaySeconds }}`

initialDelaySeconds:
key `initialDelaySeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 99:
`            periodSeconds: {{ .Values.probes.periodSeconds }}`

periodSeconds:
key `periodSeconds`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 100:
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

Line 101:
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

Line 102:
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

Line 103:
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

Line 104:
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

Line 105:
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

Line 106:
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

Line 107:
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

Line 108:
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

Line 109:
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

Line 110:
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

Line 111:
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

Line 112:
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

Line 113:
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

Line 114:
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

Line 115:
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

Line 116:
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

Line 117:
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

Line 118:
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

Line 119:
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
