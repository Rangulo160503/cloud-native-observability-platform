{{- define "irg.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{- define "irg.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{- define "irg.labels" -}}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{ include "irg.selectorLabels" . }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
app.kubernetes.io/part-of: platform-observability-runtime
app.kubernetes.io/component: identity-issuer
platform.runtime/layer: identity
platform.runtime/tier: control-plane
platform.runtime/owner: platform-security
{{- end }}

{{- define "irg.selectorLabels" -}}
app.kubernetes.io/name: identity-runtime-gateway
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}

{{- define "irg.serviceAccountName" -}}
{{- if .Values.serviceAccount.create }}
{{- default (include "irg.fullname" .) .Values.serviceAccount.name }}
{{- else }}
{{- default "default" .Values.serviceAccount.name }}
{{- end }}
{{- end }}

{{- define "irg.image" -}}
{{- printf "%s:%s" .Values.image.repository (default .Chart.AppVersion .Values.image.tag) }}
{{- end }}

{{- define "irg.realmImportConfigMap" -}}
{{- default (printf "%s-realms-import" (include "irg.fullname" .)) .Values.realmImport.configMapName }}
{{- end }}
