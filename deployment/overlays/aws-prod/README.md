# aws-prod

aws-prod:
AWS production label defaults

purpose:
patch cluster registration labels

runtime:
Argo cluster generator selects prod

dependency:
base/ applied

future:
IRSA annotations patch

failure:
prod cluster never receives apps
