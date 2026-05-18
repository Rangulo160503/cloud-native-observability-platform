# azure-prod

azure-prod:
Azure production overlay slot

purpose:
AKS-specific kustomize deltas

runtime:
patch for azure-aks-prod-weu style clusters

dependency:
base/; terraform aks module when active

future:
workload identity patches

failure:
Azure prod cluster out of sync with Git
