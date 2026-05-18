[CmdletBinding()]
param(
  [switch]$SkipArgoCD
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path
$ClusterConfig = Join-Path $RepoRoot "local-dev\k3d\cluster.yaml"

function Assert-Command([string]$Name) {
  if (-not (Get-Command $Name -ErrorAction SilentlyContinue)) {
    throw "Required command not on PATH: $Name"
  }
}

Assert-Command docker
Assert-Command k3d
Assert-Command kubectl

k3d cluster create --config $ClusterConfig
kubectl cluster-info
kubectl apply -k (Join-Path $RepoRoot "deployment\overlays\base")

if (-not $SkipArgoCD) {
  kubectl apply -k (Join-Path $RepoRoot "deployment\argocd\bootstrap")
  kubectl -n argocd wait deployment/argocd-server --for=condition=Available --timeout=300s
  kubectl apply -f (Join-Path $RepoRoot "deployment\argocd\projects\")
}
