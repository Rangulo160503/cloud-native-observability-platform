#!/usr/bin/env python3
"""Write README.md in every runtime folder using the mandated format."""
from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# name, purpose, runtime, dependency, future, failure
SPECS: dict[str, tuple[str, str, str, str, str, str]] = {
    ".": (
        "platform-observability-runtime repo root",
        "index runtime ownership per top-level tree",
        "operators land here then descend folder README → *.explained.md",
        "all subsystems below",
        "multi-cloud prod roots; full service code; populated troubleshooting breaks",
        "no navigation anchor; runtime boundaries opaque",
    ),
    "backend": (
        "telemetry persistence and query stack",
        "hosts OTLP backend stages + Prometheus + Grafana chart roots",
        "gateway exporters terminate into Services defined under this tree when wired",
        "observability gateway otlp/backend; deployment ApplicationSet backend.yaml",
        "HA backends; tenant isolation; long-term storage",
        "gateway export succeeds with nowhere to land",
    ),
    "backend/grafana": (
        "metrics/logs visualization runtime",
        "Grafana Helm chart root for dashboards",
        "operators query Prometheus/Loki targets after sync",
        "prometheus datasource; platform-backend namespace",
        "SLO dashboards; trace-to-log correlation panels",
        "no UI for on-call; manual kubectl port-forward hacks",
    ),
    "backend/prometheus": (
        "metrics TSDB scrape and query runtime",
        "Prometheus stack chart root",
        "scrapes ServiceMonitors; remote_write optional",
        "otel metrics pipeline or service monitors",
        "federation; long-term remote storage",
        "metrics only live in collector self-metrics",
    ),
    "backend/otlp-backend": (
        "OTLP signal backend pipeline root",
        "multi-stage backend after collector export",
        "gateway → acceptor → processor → writer; reader for queries",
        "otel-collector-gateway BACKEND_OTLP_ENDPOINT",
        "multi-tenant routing; auth at acceptor",
        "traces/metrics/logs dropped at gateway queue",
    ),
    "backend/otlp-backend/acceptor": (
        "telemetry ingestion boundary",
        "receive OTLP payloads from collectors",
        "first backend hop after collector export",
        "OTLP exporters from gateway collectors",
        "authentication; tenant routing; rate limiting",
        "telemetry never enters backend processing",
    ),
    "backend/otlp-backend/processor": (
        "backend signal mutation boundary",
        "normalize/enrich/dedupe batches post-accept",
        "between acceptor and writer",
        "acceptor gRPC/HTTP stream",
        "PII redaction; metric aggregation; trace indexing prep",
        "raw payloads hit writer unprocessed",
    ),
    "backend/otlp-backend/reader": (
        "telemetry query API boundary",
        "serve read path for APIs and Grafana",
        "query processors hit storage indexes",
        "writer-persisted data; identity auth for read",
        "trace query API; metric query facade",
        "control plane cannot fetch historical signals",
    ),
    "backend/otlp-backend/writer": (
        "telemetry persistence boundary",
        "persist processed signals into storage",
        "final backend pipeline stage",
        "processed telemetry batches from processor",
        "ClickHouse writers; object storage sinks; cold storage export",
        "signals dropped before persistence",
    ),
    "deployment": (
        "GitOps runtime layer",
        "applies workloads into Kubernetes via Argo CD + Helm + Kustomize",
        "Git commit → sync → Pods/Services/Policies",
        "Kubernetes API; Argo CD controllers; cluster secrets",
        "multi-cluster ApplicationSets per cloud overlay",
        "applications never sync into cluster",
    ),
    "deployment/argocd": (
        "Argo CD manifest tree",
        "install, app-of-apps, ApplicationSets, AppProjects",
        "continuous reconciliation loop",
        "argocd namespace; CRDs",
        "sync windows; promotion workflows",
        "Helm charts never rendered to cluster",
    ),
    "deployment/argocd/app-of-apps": (
        "GitOps bootstrap root Application",
        "creates root synchronization object for ApplicationSets",
        "starts GitOps reconciliation chain",
        "argocd namespace/controllers",
        "environment-specific root apps per cluster",
        "ApplicationSets never deploy",
    ),
    "deployment/argocd/applicationsets": (
        "multi-cluster fan-out generators",
        "matrix/list/cluster generators → Applications",
        "one Helm release per service×cluster",
        "cluster secrets labeled platform.runtime/*",
        "progressive delivery hooks",
        "zero Applications when labels mismatch",
    ),
    "deployment/argocd/bootstrap": (
        "Argo CD control plane install",
        "kubectl-applied kustomize before root app",
        "argocd-server becomes Available",
        "cluster API credentials",
        "HA Argo; SSO",
        "root-application cannot run",
    ),
    "deployment/argocd/projects": (
        "Argo AppProject RBAC fences",
        "restrict repos/namespaces/clusters per team",
        "deny illegal sync destinations",
        "bootstrap complete",
        "prod manual sync gates",
        "sync denied: project not allowed",
    ),
    "deployment/helm-charts": (
        "Helm render sources per workload",
        "template expansion to Kubernetes objects",
        "DaemonSet agent; Deployments; NetworkPolicies",
        "ApplicationSet path references",
        "chart versioning; OCI registry publish",
        "empty cluster despite Argo Healthy",
    ),
    "deployment/helm-charts/otel-collector-agent/templates": (
        "agent Kubernetes object templates",
        "DaemonSet/ConfigMap/RBAC/Service render",
        "node-local collector pods",
        "values.yaml + observability/otel-collector-agent/config.yaml semantics",
        "hostNetwork option; additional receivers",
        "helm template yields no DaemonSet",
    ),
    "deployment/helm-charts/otel-collector-gateway/templates": (
        "gateway Kubernetes object templates",
        "Deployment/ConfigMap/ClusterRole render",
        "cluster-wide sampling + export",
        "values.yaml + observability/otel-collector-gateway/config.yaml",
        "HPA; additional exporters",
        "no gateway Deployment",
    ),
    "deployment/helm-charts/telemetry-ingestion-gateway/templates": (
        "TIG workload templates",
        "Deployment/Service/NetworkPolicy render",
        "ingestion API pods in platform-ingestion",
        "values.yaml image and OTLP env",
        "HPA; ingress",
        "TIG service missing",
    ),
    "deployment/helm-charts/onboarding-metadata-service/templates": (
        "OMS workload templates",
        "Deployment/Service/RBAC render",
        "metadata API pods",
        "identity JWT validation",
        "caching layer sidecar",
        "onboarding API absent",
    ),
    "deployment/helm-charts/runtime-trace-router/templates": (
        "RTR workload templates",
        "trace routing worker manifests",
        "consumes/produces trace-related traffic",
        "OTLP from SDK",
        "sampling headers propagation",
        "trace routing logic not deployed",
    ),
    "deployment/helm-charts/observability-control-plane/templates": (
        "OCP workload templates",
        "control API Deployment/Policy render",
        "platform-observability pods",
        "NetworkPolicy base overlay",
        "admin API auth",
        "control APIs unavailable",
    ),
    "deployment/helm-charts/identity-runtime-gateway/templates": (
        "Keycloak workload templates",
        "Deployment/Service/Realm import render",
        "IdP pods platform-identity",
        "realm JSON from identity/realms",
        "federation; HA Keycloak",
        "no token issuer",
    ),
    "deployment/helm-charts/cluster-runtime-observability/templates": (
        "cluster observability templates slot",
        "kube-state-metrics + OTLP sidecar manifests",
        "cluster-level metric emission",
        "values when chart populated",
        "node/problem detectors",
        "cluster metrics gap",
    ),
    "deployment/overlays": (
        "Kustomize environment patches",
        "compose base + cloud/env deltas",
        "kubectl apply -k patches namespaces/policies",
        "base/ before Helm",
        "per-tenant overlays",
        "wrong env labels on cluster",
    ),
    "deployment/overlays/base": (
        "cluster-wide baseline policies",
        "namespaces + default-deny NetworkPolicies",
        "bootstrap applies before Helm",
        "CNI with NetworkPolicy support",
        "additional namespace tiers",
        "OTLP blocked by implicit allow-all confusion",
    ),
    "deployment/overlays/aws-prod": (
        "AWS production label defaults",
        "patch cluster registration labels",
        "Argo cluster generator selects prod",
        "base/ applied",
        "IRSA annotations patch",
        "prod cluster never receives apps",
    ),
    "deployment/overlays/aws-stage": (
        "AWS staging label defaults",
        "patch staging cluster labels",
        "pre-prod GitOps validation",
        "base/",
        "scaled-down resource patches",
        "stage cluster skipped by generators",
    ),
    "deployment/overlays/azure-prod": (
        "Azure production overlay slot",
        "AKS-specific kustomize deltas",
        "patch for azure-aks-prod-weu style clusters",
        "base/; terraform aks module when active",
        "workload identity patches",
        "Azure prod cluster out of sync with Git",
    ),
    "deployment/overlays/oci-prod": (
        "OCI production overlay slot",
        "OKE-specific kustomize deltas",
        "patch for oci-oke-prod-iad clusters",
        "base/; terraform oke module when active",
        "OCI IAM annotations",
        "OCI prod cluster missing platform labels",
    ),
    "identity": (
        "identity configuration root",
        "Keycloak realm and OAuth client definitions",
        "realm import on identity-runtime-gateway start",
        "deployment identity chart; platform-identity ns",
        "federation; step-up auth",
        "service-to-service JWT issuance fails",
    ),
    "identity/realms": (
        "Keycloak realm JSON boundary",
        "realm structure: clients, roles, flows",
        "mounted into realm-import ConfigMap",
        "identity-runtime-gateway chart",
        "per-environment realm variants",
        "default master-only realm; wrong audiences",
    ),
    "identity/clients": (
        "OAuth client definition boundary",
        "client_credentials clients per platform service",
        "tokens with audience for TIG/OMS/RTR/OCP",
        "realm import; identity chart",
        "rotating client secrets via ESO",
        "401 between platform microservices",
    ),
    "infrastructure": (
        "cloud provisioning entry",
        "Terraform-only under terraform/",
        "apply creates VPC+EKS (AWS dev today)",
        "AWS account; remote state prerequisites",
        "azure/; oci/ live roots active",
        "no kube API for deployment/",
    ),
    "infrastructure/terraform": (
        "Terraform module + live roots",
        "reusable infra building blocks",
        "graph: network → eks_cluster",
        "S3+DynamoDB+KMS backend",
        "multi-region state",
        "init/plan/apply blocked",
    ),
    "infrastructure/terraform/live": (
        "environment Terraform roots",
        "separate state per env directory",
        "dev/stage/prod never share state key",
        "backend.tf per env",
        "workspace automation",
        "state overwrite across envs",
    ),
    "infrastructure/terraform/live/aws": (
        "AWS live stacks parent",
        "dev/stage/prod EKS roots",
        "each with own backend key",
        "modules/network, modules/eks-cluster",
        "multi-account backend buckets",
        "wrong account credentials",
    ),
    "infrastructure/terraform/live/aws/dev": (
        "AWS development EKS root",
        "spot node group; public+private API",
        "aws-eks-dev-use1",
        "remote state bucket platform-observability-dev-state",
        "identical modules with smaller SKUs",
        "no dev cluster for k3d parity tests against AWS",
    ),
    "infrastructure/terraform/live/aws/stage": (
        "AWS staging EKS root",
        "pre-prod capacity and labels",
        "stage cluster registration in Argo",
        "separate state from dev/prod",
        "on-demand nodes; stricter SGs",
        "promotion pipeline has no target",
    ),
    "infrastructure/terraform/live/aws/prod": (
        "AWS production EKS root",
        "prod SKUs; manual apply gates expected",
        "aws-eks-prod-use1 style naming",
        "prod state bucket/key isolated",
        "multi-AZ on-demand; private-only API option",
        "prod outage from dev tfvars apply",
    ),
    "infrastructure/terraform/live/azure": (
        "Azure live root slot",
        "AKS cluster provisioning entry",
        "azure-aks-prod-weu when activated",
        "modules/aks-cluster stub→active",
        "workload identity; azure CNI",
        "no AKS target for azure-prod overlay",
    ),
    "infrastructure/terraform/live/oci": (
        "OCI live root slot",
        "OKE cluster provisioning entry",
        "oci-oke-prod-iad when activated",
        "modules/oke-cluster stub→active",
        "OCI VCN native pod networking",
        "no OKE target for oci-prod overlay",
    ),
    "infrastructure/terraform/modules": (
        "shared Terraform modules library",
        "network, eks, iam, storage, aks, oke",
        "called from live roots",
        "provider versions from caller",
        "extract service mesh VPC module",
        "live root plan fails on missing module output",
    ),
    "infrastructure/terraform/modules/network": (
        "VPC fabric module",
        "VPC, subnets, IGW, NAT, routes",
        "private subnets → EKS nodes",
        "availability_zones, cidr inputs",
        "transit gateway attachment",
        "nodes without egress; LB pending",
    ),
    "infrastructure/terraform/modules/eks-cluster": (
        "EKS control plane + node groups",
        "API server endpoints; managed nodes",
        "join in private subnets",
        "module.network outputs",
        "Karpenter; Fargate profiles",
        "kubectl cannot reach API",
    ),
    "infrastructure/terraform/modules/aks-cluster": (
        "AKS cluster module stub",
        "Azure Kubernetes Service definition",
        "inactive until .stub promoted to .tf",
        "azurerm provider; network module counterpart",
        "azure live root wiring",
        "azure overlay has no cluster",
    ),
    "infrastructure/terraform/modules/oke-cluster": (
        "OKE cluster module stub",
        "Oracle Kubernetes Engine definition",
        "inactive until .stub promoted to .tf",
        "oci provider",
        "oci live root wiring",
        "oci overlay has no cluster",
    ),
    "infrastructure/terraform/modules/iam-foundations": (
        "IAM baseline module",
        "roles/policies for platform operators and nodes",
        "IRSA trust policies when wired",
        "account id, OIDC provider outputs from EKS",
        "permission boundaries; SCP-aligned roles",
        "pods cannot assume AWS roles",
    ),
    "infrastructure/terraform/modules/storage": (
        "persistent storage module",
        "EBS/EFS/S3 primitives for stateful components",
        "PVC classes for backends",
        "network module subnets",
        "encrypted volumes; lifecycle policies",
        "Keycloak/grafana data lost on restart",
    ),
    "local-dev": (
        "laptop cluster tooling",
        "k3d create/destroy without AWS",
        "bootstrap.ps1 mirrors deployment Git paths",
        "docker; k3d; kubectl",
        "tilt/skaffold live reload",
        "no local validation of GitOps/OTel",
    ),
    "local-dev/k3d": (
        "k3d cluster spec and scripts",
        "hostPort OTLP 4317/4318; registry :5000",
        "cluster create → overlay → optional Argo",
        "deployment/overlays/base",
        "multi-cluster k3d fleet",
        "port conflicts; no cluster",
    ),
    "local-dev/seeds": (
        "local bootstrap data seeds",
        "test tenants; sample realm fragments; fake traffic configs",
        "applied after cluster up for demos",
        "k3d bootstrap complete",
        "synthetic trace generators",
        "empty cluster exercises only",
    ),
    "observability": (
        "OpenTelemetry canonical config tree",
        "collector YAML + pipeline slices + stage dirs",
        "signal → receiver → processor → export",
        "deployment otel Helm charts copy semantics",
        "vendor-neutral pipeline library",
        "Helm drift from canonical behavior",
    ),
    "observability/otel-collector-agent": (
        "node agent collector config",
        "DaemonSet-equivalent OTel config",
        "per-node OTLP + hostmetrics + kubeletstats + filelog",
        "pod SDK OTLP; Helm daemonset",
        "eBPF receiver option",
        "node blind; no per-node metrics",
    ),
    "observability/otel-collector-gateway": (
        "cluster gateway collector config",
        "tail_sampling + k8sattributes + backend export",
        "all agents → gateway → backend",
        "K8s API; BACKEND_OTLP_ENDPOINT",
        "adaptive sampling",
        "wrong sample rate; backend overload",
    ),
    "observability/pipelines": (
        "single-signal pipeline slices",
        "traces/metrics/logs yaml for validate/diff",
        "otelcontribcol --config dry-run",
        "same env vars as gateway",
        "ci policy tests per signal",
        "invalid yaml blocks release",
    ),
    "observability/receivers": (
        "telemetry ingress layer",
        "define how signals enter the collector",
        "executed at pipeline entry; OTLP listen ports open",
        "downstream processors/ and service.pipelines.receivers",
        "split OTLP vs hostmetrics vs kubeletstats files",
        "signals never enter pipeline",
    ),
    "observability/processors": (
        "telemetry mutation layer",
        "transform signals between ingestion and export",
        "executed during pipeline processing in declared order",
        "requires upstream receivers",
        "redaction; sampling; normalization; attribute mutation",
        "signals exported without transformation",
    ),
    "observability/exporters": (
        "telemetry egress layer",
        "define where signals leave the collector",
        "executed after batch; queues and retries apply",
        "requires upstream processors",
        "kafka; dual-write; per-tenant endpoints",
        "data stuck in collector queues until dropped",
    ),
    "observability/sdk": (
        "application instrumentation layer",
        "resource attributes and OTLP exporter setup for apps",
        "services/ code emits traces at runtime",
        "otel-collector-agent OTLP :4317",
        "language SDK snippets; auto-instrumentation packs",
        "missing service.name breaks gateway tail_sampling policies",
    ),
    "services": (
        "application source ownership root",
        "business workload code per platform service",
        "pods emit OTLP traces/metrics/logs",
        "deployment helm charts; identity clients",
        "production container builds",
        "ImagePullBackOff; no trace generation",
    ),
    "services/telemetry-ingestion-gateway": (
        "TIG application source boundary",
        "ingestion API implementation",
        "HTTP/gRPC ingest; forwards/internal OTLP",
        "OTel SDK → agent",
        "rate limits; auth middleware",
        "platform-ingestion Deployment empty",
    ),
    "services/onboarding-metadata-service": (
        "OMS application source boundary",
        "tenant/service metadata API",
        "CRUD metadata used by control plane",
        "identity JWT",
        "bulk import jobs",
        "onboarding flows stall",
    ),
    "services/runtime-trace-router": (
        "RTR application source boundary",
        "trace routing and policy enforcement worker",
        "head-based routing decisions",
        "OTLP traces with baggage",
        "tail sampling hints upstream",
        "traces reach wrong backend shard",
    ),
    "services/observability-control-plane": (
        "OCP application source boundary",
        "platform control API for observability config",
        "queries reader; pushes pipeline config",
        "identity; backend reader",
        "GitOps config API",
        "operators cannot manage platform",
    ),
    "services/cluster-runtime-observability": (
        "cluster observability agent source boundary",
        "kube-state-metrics style emitters",
        "cluster-level metrics via OTLP",
        "otel agent DaemonSet",
        "Kubernetes events exporter",
        "missing cluster SLO metrics",
    ),
    "services/identity-runtime-gateway": (
        "identity gateway service source slot",
        "thin wrapper if custom IdP glue needed",
        "most logic in Keycloak chart",
        "identity/realms",
        "custom login extensions",
        "duplicate with helm chart only deployment",
    ),
    "troubleshooting": (
        "observability failure lab root",
        "intentional break/fix scenarios",
        "apply break.yaml → diagnose → fix.yaml",
        "working baseline deployment+observability",
        "CI smoke for runbooks",
        "on-call learns only in prod incidents",
    ),
}

SCENARIOS = {
    "scenario-01-traces-not-exported": (
        "backend export break lab",
        "gateway cannot reach OTLP backend acceptor",
        "apply break manifests; traces stall in gateway queue",
        "working gateway and backend Services",
        "break.yaml fix.yaml runbook.md",
        "false negative: think SDK broken while export dead",
    ),
    "scenario-02-exporter-misconfig": (
        "exporter endpoint misconfig lab",
        "wrong BACKEND_OTLP_ENDPOINT or TLS flags",
        "collector retry exhaustion then drop",
        "gateway configmap env",
        "tls rotate drills",
        "sporadic trace loss after helm upgrade",
    ),
    "scenario-03-namespace-isolation": (
        "NetworkPolicy isolation lab",
        "OTLP egress denied between namespaces",
        "pods timeout to collector",
        "base networkpolicies",
        "zero-trust tightening exercises",
        "silent trace loss with healthy pods",
    ),
    "scenario-04-dns-resolution": (
        "DNS egress break lab",
        "CoreDNS unreachable from platform-observability",
        "OTLP hostnames fail resolve",
        "allow-dns-egress policy",
        "ndots tuning cases",
        "intermittent export failures",
    ),
    "scenario-05-auth-routing": (
        "identity auth routing lab",
        "JWT audience or client mismatch",
        "401 on service calls; no traces from gateway",
        "identity clients and realms",
        "token expiry drills",
        "authenticated traffic never reaches ingestion",
    ),
    "scenario-06-pipeline-drops": (
        "collector memory_limiter lab",
        "limit too low → drops under burst",
        "agent/gateway restarts or span loss",
        "memory limits in helm values",
        "load test scripts",
        "missing traces only under load",
    ),
    "scenario-07-collector-unhealthy": (
        "collector health probe lab",
        "health_check extension misbound",
        "DaemonSet/Deployment NotReady",
        "agent/gateway pods",
        "probe path/port mismatches",
        "no node collection; cascading unready",
    ),
    "scenario-08-rbac-denied": (
        "k8sattributes RBAC lab",
        "ClusterRole missing pods get",
        "spans without k8s.pod.name",
        "otel collector clusterrole",
        "least-privilege tightening",
        "tail_sampling service policies miss",
    ),
    "scenario-09-runtime-communication": (
        "service-to-service runtime lab",
        "mTLS or NetworkPolicy between app tiers",
        "broken distributed traces across services",
        "platform-services helm releases",
        "mesh headers validation",
        "partial traces in backend",
    ),
}

CHARTS = {
    "telemetry-ingestion-gateway": SPECS["services/telemetry-ingestion-gateway"],
    "onboarding-metadata-service": SPECS["services/onboarding-metadata-service"],
    "runtime-trace-router": SPECS["services/runtime-trace-router"],
    "observability-control-plane": SPECS["services/observability-control-plane"],
    "cluster-runtime-observability": SPECS["services/cluster-runtime-observability"],
    "otel-collector-agent": SPECS["observability/otel-collector-agent"],
    "otel-collector-gateway": SPECS["observability/otel-collector-gateway"],
    "identity-runtime-gateway": SPECS["identity"],
}


def render(
    name: str,
    meaning: str,
    purpose: str,
    runtime: str,
    dependency: str,
    future: str,
    failure: str,
) -> str:
    title = name.split("/")[-1] if "/" in name else name
    if title == ".":
        title = "platform-observability-runtime"
    return f"""# {title}

{title}:
{meaning}

purpose:
{purpose}

runtime:
{runtime}

dependency:
{dependency}

future:
{future}

failure:
{failure}
"""


def write_readme(rel: str, spec: tuple[str, str, str, str, str, str]) -> None:
    path = ROOT / rel / "README.md" if rel != "." else ROOT / "README.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    name = rel if rel != "." else "platform-observability-runtime"
    path.write_text(render(name, *spec), encoding="utf-8")
    print(path.relative_to(ROOT))


def main() -> None:
    for rel, spec in SPECS.items():
        if rel == ".":
            continue  # root README maintained manually with top-level map
        write_readme(rel, spec)
    for rel, spec in SCENARIOS.items():
        write_readme(f"troubleshooting/{rel}", spec)
    for chart, spec in CHARTS.items():
        write_readme(f"deployment/helm-charts/{chart}", spec)
        if chart == "cluster-runtime-observability":
            continue
        tpl = f"deployment/helm-charts/{chart}/templates"
        if (ROOT / tpl).exists() and tpl not in SPECS:
            write_readme(tpl, (
                f"{chart} Kubernetes template boundary",
                spec[1],
                "helm template → manifests",
                f"deployment/helm-charts/{chart}/values.yaml",
                "additional template files",
                "empty render",
            ))


if __name__ == "__main__":
    main()
