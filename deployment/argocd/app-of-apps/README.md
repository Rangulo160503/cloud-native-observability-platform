# app-of-apps

app-of-apps:
GitOps bootstrap root Application

purpose:
creates root synchronization object for ApplicationSets

runtime:
starts GitOps reconciliation chain

dependency:
argocd namespace/controllers

future:
environment-specific root apps per cluster

failure:
ApplicationSets never deploy
