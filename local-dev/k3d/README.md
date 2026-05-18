# k3d

k3d:
k3d cluster spec and scripts

purpose:
hostPort OTLP 4317/4318; registry :5000

runtime:
cluster create → overlay → optional Argo

dependency:
deployment/overlays/base

future:
multi-cluster k3d fleet

failure:
port conflicts; no cluster
