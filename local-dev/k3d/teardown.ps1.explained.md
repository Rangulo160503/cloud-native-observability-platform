# teardown.ps1 — line parse

Source: `teardown.ps1`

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
`param()`

param():
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 3:
``

---

Line 4:
`$ErrorActionPreference = "Continue"`

$ErrorActionPreference = "Continue":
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
`k3d cluster delete platform-observability-runtime`

k3d cluster delete platform-observabilit:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
`k3d registry delete platform-observability-registry.localhost 2>$null`

k3d registry delete platform-observabili:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
