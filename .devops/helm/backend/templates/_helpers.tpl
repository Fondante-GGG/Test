{{/*
Expand the name of the chart.
*/}}
{{- define "chart.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Create a default fully qualified app name.
*/}}
{{- define "chart.fullname" -}}
{{- if .Values.fullnameOverride }}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- $name := default .Chart.Name .Values.nameOverride }}
{{- if contains $name .Release.Name }}
{{- .Release.Name | trunc 63 | trimSuffix "-" }}
{{- else }}
{{- printf "%s-%s" $name .Release.Name | trunc 63 | trimSuffix "-" }}
{{- end }}
{{- end }}
{{- end }}

{{/*
Create chart name and version as used by the chart label.
*/}}
{{- define "chart.chart" -}}
{{- printf "%s-%s" .Chart.Name .Chart.Version | replace "+" "_" | trunc 63 | trimSuffix "-" }}
{{- end }}

{{/*
Common labels
*/}}
{{- define "chart.labels" -}}
helm.sh/chart: {{ include "chart.chart" . }}
{{ include "chart.selectorLabels" . }}
{{- if .Chart.AppVersion }}
app.kubernetes.io/version: {{ .Chart.AppVersion | quote }}
{{- end }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
{{- end }}

{{/*
Selector labels
*/}}
{{- define "chart.selectorLabels" -}}
app.kubernetes.io/name: {{ include "chart.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}

{{/*
Common container definition
*/}}
{{- define "chart.container" -}}
name: {{ .name }}
image: {{ .root.Values.image.repository }}:{{ default "latest" .root.Values.image.tag }}
imagePullPolicy: {{ .root.Values.image.pullPolicy }}
command: {{ .root.Values.command | toJson }}
{{- with .resources }}
resources:
  {{- toYaml . | nindent 2 }}
{{- end }}
{{- with .ports }}
ports:
  {{- toYaml . | nindent 2 }}
{{- end }}
envFrom:
- secretRef:
    name: {{ include "chart.fullname" .root }}-secrets
securityContext:
  {{- toYaml .root.Values.securityContext | nindent 2 }}
{{- if .root.Values.probes.enabled }}
{{- include "chart.probes" . | nindent 0 }}
{{- end }}
{{- end }}

{{/*
Topology Spread Constraints helper
Generates topology spread configuration for pod distribution across the cluster.

Parameters:
  - . (root context)
  - .component (optional): Component name for specific deployments (e.g., "worker")

Usage:
  {{- include "chart.topologySpreadConstraints" . | nindent 6 }}
  or
  {{- include "chart.topologySpreadConstraints" (dict "Values" .Values "component" "worker" "Chart" .Chart "Release" .Release) | nindent 6 }}
*/}}
{{- define "chart.topologySpreadConstraints" -}}
{{- if .Values.topologySpread.enabled }}
topologySpreadConstraints:
- maxSkew: {{ .Values.topologySpread.maxSkew }}
  topologyKey: {{ .Values.topologySpread.topologyKey }}
  whenUnsatisfiable: {{ .Values.topologySpread.whenUnsatisfiable }}
  labelSelector:
    matchLabels:
      {{- include "chart.selectorLabels" . | nindent 6 }}
      {{- if .component }}
      component: {{ .component }}
      {{- end }}
{{- end }}
{{- end }}

{{/*
Health probes
*/}}
{{- define "chart.probes" -}}
livenessProbe:
  httpGet:
    path: /health
    port: http
  initialDelaySeconds: 30
  periodSeconds: 10
readinessProbe:
  httpGet:
    path: /ready
    port: http
  initialDelaySeconds: 5
  periodSeconds: 5
{{- end }}

{{/*
Volume mounts helper
*/}}
{{- define "chart.volumeMounts" -}}
{{- range .Values.persistentVolumeClaims.mounts }}
- name: data-volume
  mountPath: {{ .mountPath }}
  subPath: {{ .subPath }}
{{- end }}
{{- end }}

{{/*
Volumes helper
*/}}
{{- define "chart.volumes" -}}
- name: data-volume
  persistentVolumeClaim:
    claimName: {{ .Values.persistentVolumeClaims.name }}
{{- end }}
