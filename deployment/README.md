# deployment

deployment:
GitOps runtime layer

purpose:
applies workloads into Kubernetes via Argo CD + Helm + Kustomize

runtime:
Git commit → sync → Pods/Services/Policies

dependency:
Kubernetes API; Argo CD controllers; cluster secrets

future:
multi-cluster ApplicationSets per cloud overlay

failure:
applications never sync into cluster
