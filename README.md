# platform-observability-runtime

Read: folder `README.md` → file `*.explained.md` beside configs.

---

platform-observability-runtime:

platform-observability-runtime:
distributed observability platform lab repo root

purpose:
separate infra, GitOps, telemetry, backend, identity, apps, failure labs

runtime:
descend one directory per runtime boundary

dependency:
none (entry point)

future:
full multi-cloud prod; all scenarios populated

failure:
boundaries invisible; wrong directory edited

---

backend:

backend:
telemetry persistence and query stack root

purpose:
OTLP backend stages, Prometheus, Grafana chart roots

runtime:
gateway `otlp/backend` terminates here when wired

dependency:
observability gateway export; deployment backend ApplicationSet

future:
acceptor→processor→writer pipeline; HA storage

failure:
signals exported then dropped

parse:
`backend/README.md`

---

deployment:

deployment:
GitOps runtime layer

purpose:
Argo CD + Helm + Kustomize → Kubernetes objects

runtime:
Git sync applies Pods, DaemonSets, NetworkPolicies

dependency:
cluster API; Argo in `argocd` namespace

future:
per-cloud overlays active on all clusters

failure:
cluster empty; OTLP path never opens

parse:
`deployment/README.md`

---

identity:

identity:
IdP configuration root

purpose:
Keycloak realms and OAuth client definitions

runtime:
realm import on identity-runtime-gateway boot

dependency:
deployment identity chart; platform-identity namespace

future:
federation; rotating client secrets

failure:
JWT issuance fails; APIs 401

parse:
`identity/README.md`

---

infrastructure:

infrastructure:
cloud provisioning entry

purpose:
Terraform VPC + EKS (+ future AKS/OKE)

runtime:
`terraform apply` → kube API endpoint

dependency:
AWS credentials; S3 state; DynamoDB locks

future:
azure/ and oci/ live roots active

failure:
no cluster to register in Argo

parse:
`infrastructure/README.md`

---

local-dev:

local-dev:
laptop cluster without AWS

purpose:
k3d bootstrap mirroring deployment paths

runtime:
`local-dev/k3d/bootstrap.ps1` → overlay → optional Argo

dependency:
docker; k3d; kubectl

future:
seed data; load generators in seeds/

failure:
cannot validate GitOps locally

parse:
`local-dev/README.md`

---

observability:

observability:
OpenTelemetry canonical pipeline configs

purpose:
agent, gateway, pipeline slices, stage decomposition dirs

runtime:
signal → receiver → processor → sampling → batch → export

dependency:
Helm otel charts embed these semantics

future:
split YAML into receivers/ processors/ exporters/

failure:
sampling/export drift vs production

parse:
`observability/README.md`

---

services:

services:
application source ownership

purpose:
one dir per platform microservice codebase

runtime:
pods emit OTLP; business logic runs here

dependency:
deployment helm charts; identity clients

future:
container images built from each dir

failure:
ImagePullBackOff; no trace generation

parse:
`services/README.md`

---

troubleshooting:

troubleshooting:
intentional failure laboratories

purpose:
break/fix/runbook per observability failure class

runtime:
apply break → observe → apply fix

dependency:
working deployment + observability baseline

future:
break.yaml fix.yaml runbook.md per scenario

failure:
only production teaches debugging

parse:
`troubleshooting/README.md`

---

signal direction:

```
services (SDK) → observability agent → observability gateway → backend acceptor → processor → writer
```

infra direction:

```
infrastructure → cluster → deployment → workloads → observability → backend
```
