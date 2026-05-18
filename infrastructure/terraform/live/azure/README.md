# azure

azure:
Azure live root slot

purpose:
AKS cluster provisioning entry

runtime:
azure-aks-prod-weu when activated

dependency:
modules/aks-cluster stub→active

future:
workload identity; azure CNI

failure:
no AKS target for azure-prod overlay
