# local-dev

local-dev:
laptop cluster tooling

purpose:
k3d create/destroy without AWS

runtime:
bootstrap.ps1 mirrors deployment Git paths

dependency:
docker; k3d; kubectl

future:
tilt/skaffold live reload

failure:
no local validation of GitOps/OTel
