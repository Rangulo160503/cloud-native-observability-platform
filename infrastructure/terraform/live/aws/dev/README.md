# dev

dev:
AWS development EKS root

purpose:
spot node group; public+private API

runtime:
aws-eks-dev-use1

dependency:
remote state bucket platform-observability-dev-state

future:
identical modules with smaller SKUs

failure:
no dev cluster for k3d parity tests against AWS
