# scenario-08-rbac-denied

scenario-08-rbac-denied:
k8sattributes RBAC lab

purpose:
ClusterRole missing pods get

runtime:
spans without k8s.pod.name

dependency:
otel collector clusterrole

future:
least-privilege tightening

failure:
tail_sampling service policies miss
