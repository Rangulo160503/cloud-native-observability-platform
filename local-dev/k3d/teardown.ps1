[CmdletBinding()]
param()

$ErrorActionPreference = "Continue"

k3d cluster delete platform-observability-runtime
k3d registry delete platform-observability-registry.localhost 2>$null
