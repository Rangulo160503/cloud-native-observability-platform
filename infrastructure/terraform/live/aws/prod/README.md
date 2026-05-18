# prod

prod:
AWS production EKS root

purpose:
prod SKUs; manual apply gates expected

runtime:
aws-eks-prod-use1 style naming

dependency:
prod state bucket/key isolated

future:
multi-AZ on-demand; private-only API option

failure:
prod outage from dev tfvars apply
