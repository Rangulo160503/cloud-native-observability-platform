# stage

stage:
AWS staging EKS root

purpose:
pre-prod capacity and labels

runtime:
stage cluster registration in Argo

dependency:
separate state from dev/prod

future:
on-demand nodes; stricter SGs

failure:
promotion pipeline has no target
