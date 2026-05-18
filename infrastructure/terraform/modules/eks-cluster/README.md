# eks-cluster

eks-cluster:
EKS control plane + node groups

purpose:
API server endpoints; managed nodes

runtime:
join in private subnets

dependency:
module.network outputs

future:
Karpenter; Fargate profiles

failure:
kubectl cannot reach API
