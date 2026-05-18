# bootstrap

bootstrap:
Argo CD control plane install

purpose:
kubectl-applied kustomize before root app

runtime:
argocd-server becomes Available

dependency:
cluster API credentials

future:
HA Argo; SSO

failure:
root-application cannot run
