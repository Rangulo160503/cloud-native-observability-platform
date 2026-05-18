# bootstrap.ps1 — line parse

Source: `bootstrap.ps1`

Line 1:
`[CmdletBinding()]`

[CmdletBinding()]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 2:
`param(`

param(:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 3:
`  [switch]$SkipArgoCD`

[switch]$SkipArgoCD:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 4:
`)`

):
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 5:
``

---

Line 6:
`$ErrorActionPreference = "Stop"`

$ErrorActionPreference = "Stop":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
`$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path`

$RepoRoot = (Resolve-Path "$PSScriptRoot:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 8:
`$ClusterConfig = Join-Path $RepoRoot "local-dev\k3d\cluster.yaml"`

$ClusterConfig = Join-Path $RepoRoot "lo:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 9:
``

---

Line 10:
`function Assert-Command([string]$Name) {`

function Assert-Command([string]$Name) {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 11:
`  if (-not (Get-Command $Name -ErrorAction SilentlyContinue)) {`

if (-not (Get-Command $Name -ErrorAction:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 12:
`    throw "Required command not on PATH: $Name"`

throw "Required command not on PATH:
key `throw "Required command not on PATH`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`  }`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 14:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 15:
``

---

Line 16:
`Assert-Command docker`

Assert-Command docker:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 17:
`Assert-Command k3d`

Assert-Command k3d:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 18:
`Assert-Command kubectl`

Assert-Command kubectl:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 19:
``

---

Line 20:
`k3d cluster create --config $ClusterConfig`

k3d cluster create --config $ClusterConf:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 21:
`kubectl cluster-info`

kubectl cluster-info:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`kubectl apply -k (Join-Path $RepoRoot "deployment\overlays\base")`

kubectl apply -k (Join-Path $RepoRoot "d:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
``

---

Line 24:
`if (-not $SkipArgoCD) {`

if (-not $SkipArgoCD) {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 25:
`  kubectl apply -k (Join-Path $RepoRoot "deployment\argocd\bootstrap")`

kubectl apply -k (Join-Path $RepoRoot "d:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 26:
`  kubectl -n argocd wait deployment/argocd-server --for=condition=Available --timeout=300s`

kubectl -n argocd wait deployment/argocd:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 27:
`  kubectl apply -f (Join-Path $RepoRoot "deployment\argocd\projects\")`

kubectl apply -f (Join-Path $RepoRoot "d:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 28:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
