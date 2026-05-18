#!/usr/bin/env python3
"""Generate <file>.explained.md beside runtime/config sources."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

HINTS: dict[str, tuple[str, str, str, str]] = {
    "apiVersion:": ("Kubernetes/CRD schema version key", "selects API group + version for admission", "kubectl / apiserver", "reject if unknown version"),
    "kind:": ("resource type", "determines controller that reconciles object", "Argo CD / K8s controllers", "wrong kind → not applied"),
    "metadata:": ("object identity block", "name/namespace/labels/finalizers", "all controllers", "duplicate name → apply conflict"),
    "name:": ("object name", "unique within namespace/kind", "etcd key path", "wrong name → wrong target"),
    "namespace:": ("K8s namespace", "RBAC + NetworkPolicy boundary", "scheduler + policies", "missing ns → create fail or wrong scope"),
    "labels:": ("selector metadata", "used by controllers and policies", "ApplicationSet / NP / Services", "missing label → generator skip"),
    "finalizers:": ("delete guards", "block removal until cleanup", "Argo CD cascade", "stuck Terminating if controller down"),
    "spec:": ("desired state", "controller reconciles to spec", "Argo / kube-controller", "drift until selfHeal"),
    "project:": ("Argo AppProject", "RBAC + repo allow list", "Argo CD", "denied sync if project blocks"),
    "repoURL:": ("Git remote", "source of truth for manifests", "Argo repo-server", "invalid URL → sync error"),
    "targetRevision:": ("Git ref", "branch/tag/commit to render", "Argo", "wrong ref → old/missing manifests"),
    "path:": ("directory in repo", "manifest root for sync", "Helm/kustomize render", "wrong path → empty sync"),
    "destination:": ("deploy target", "cluster + namespace for apply", "Argo application-controller", "wrong cluster → wrong env"),
    "server:": ("K8s API URL", "which cluster receives manifests", "Argo cluster secret", "unreachable → sync failed"),
    "syncPolicy:": ("automation rules", "prune/selfHeal/auto-sync", "Argo", "manual if absent"),
    "prune:": ("orphan deletion", "true=delete resources removed from Git", "Argo sync", "false=ghost resources remain"),
    "selfHeal:": ("drift correction", "true=revert manual kubectl edits", "Argo", "false=cluster drift persists"),
    "automated:": ("auto sync trigger", "sync on Git change without UI", "Argo", "false=requires manual sync"),
    "generators:": ("ApplicationSet inputs", "list/matrix/cluster generators", "ApplicationSet controller", "empty → no apps"),
    "matrix:": ("cartesian fan-out", "combines N×M parameter sets", "ApplicationSet", "typo → zero Applications"),
    "template:": ("Application blueprint", "Go template per generator row", "ApplicationSet", "render error → no app"),
    "goTemplate:": ("Go text/template", "template syntax for names/paths", "ApplicationSet", "missingkey=error fails fast"),
    "receivers:": ("OTel ingress section", "telemetry entrypoints", "collector pipelines", "no signal enters"),
    "processors:": ("OTel mutation stage", "limit/enrich/sample/batch", "ordered pipeline list", "wrong order → bad sampling"),
    "exporters:": ("OTel egress section", "push to gateway/backend", "downstream OTLP", "export fail → data loss"),
    "service:": ("OTel wiring", "binds receivers/processors/exporters", "collector runtime", "miswire → pipeline idle"),
    "pipelines:": ("per-signal routes", "traces/metrics/logs paths", "collector", "signal type unrouted"),
    "memory_limiter:": ("heap guard", "drop before OOMKill", "must be first processor", "OOM restart"),
    "batch:": ("export batching", "aggregate records for RPC efficiency", "before exporter", "tiny batches → CPU cost"),
    "tail_sampling:": ("trace keep/drop", "decision after trace complete", "traces pipeline only", "wrong order → blind policies"),
    "k8sattributes:": ("K8s API enrich", "pod/namespace labels on signals", "needs SA RBAC", "missing attrs"),
    "resource:": ("attribute upsert", "cluster/env/cloud tags", "all signals", "backend can't slice"),
    "otlp:": ("OTLP receiver/exporter", "gRPC/HTTP telemetry protocol", "SDK compatibility", "protocol mismatch"),
    "endpoint:": ("host:port bind or target", "listen or dial address", "network path", "refused/timeout"),
    "module ": ("Terraform module call", "reusable infra unit", "terraform graph", "apply order break"),
    "cidr_block": ("VPC CIDR", "IPv4 space for VPC", "subnets must fit inside", "overlap → routing break"),
    "source =": ("module path", "where .tf module lives", "terraform init", "not found → init fail"),
    "output ": ("Terraform output", "exported value after apply", "kubeconfig/CI consumers", "missing output → no wiring"),
    "backend ": ("remote state config", "S3+Dynamo lock", "terraform init", "local state fork risk"),
    "bucket": ("S3 state bucket", "stores terraform.tfstate", "AWS S3", "wrong bucket → wrong env state"),
    "policyTypes:": ("NP directions", "Ingress and/or Egress rules", "CNI enforcement", "default deny if only deny policy"),
    "podSelector:": ("NP pod filter", "{} = all pods in namespace", "CNI", "wrong selector → rule ignored"),
    "egress:": ("outbound allow rules", "permitted destinations/ports", "CNI", "blocked → OTLP/DNS fail"),
    "ingress:": ("inbound allow rules", "who can connect to pods", "CNI", "blocked → gateway unreachable"),
}


def hint_for_line(line: str) -> tuple[str, str, str, str]:
    stripped = line.strip()
    for key, h in HINTS.items():
        if key in line or stripped.startswith(key.rstrip(":")):
            return h
    if stripped.startswith("#") or not stripped:
        return ("comment/blank", "no runtime effect", "n/a", "n/a")
    if ":" in stripped and not stripped.startswith("-"):
        key = stripped.split(":", 1)[0]
        return (
            f"key `{key}`",
            "see parent block in source file",
            "varies by block",
            "invalid value → config reject or silent misconfig",
        )
    return (
        "statement",
        "structural/config line",
        "parent block",
        "syntax error at load",
    )


def explain_file(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    out: list[str] = [f"# {path.name} — line parse", "", f"Source: `{path.name}`", ""]
    for i, line in enumerate(lines, 1):
        kw, runtime, dep, fail = hint_for_line(line)
        out.append(f"Line {i}:")
        out.append(f"`{line}`")
        out.append("")
        if line.strip():
            token = line.strip().split(":")[0] if ":" in line else line.strip()[:40]
            out.append(f"{token}:")
            out.append(kw)
            out.append("")
            out.append("runtime:")
            out.append(runtime)
            out.append("")
            out.append("dependency:")
            out.append(dep)
            out.append("")
            out.append("failure:")
            out.append(fail)
        out.append("---")
        out.append("")
    dest = path.parent / f"{path.name}.explained.md"
    dest.write_text("\n".join(out), encoding="utf-8")
    print(dest.relative_to(ROOT))


def main() -> None:
    patterns = [
        "deployment/argocd/app-of-apps/*.yaml",
        "deployment/argocd/applicationsets/*.yaml",
        "deployment/overlays/base/*.{yaml,yml}",
        "deployment/helm-charts/*/values.yaml",
        "deployment/helm-charts/*/values-dev.yaml",
        "observability/otel-collector-agent/config.yaml",
        "observability/otel-collector-gateway/config.yaml",
        "observability/pipelines/*.yaml",
        "infrastructure/terraform/live/aws/dev/*.tf",
        "infrastructure/terraform/modules/network/main.tf",
        "local-dev/k3d/*.{yaml,ps1}",
    ]
    for pat in patterns:
        for p in ROOT.glob(pat):
            if p.suffix == ".md" or p.name.endswith(".explained.md"):
                continue
            explain_file(p)


if __name__ == "__main__":
    main()
