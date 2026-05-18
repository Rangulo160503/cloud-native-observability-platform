# main.tf — line parse

Source: `main.tf`

Line 1:
`locals {`

locals {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 2:
`  cluster_identifier = "aws-eks-dev-use1"`

cluster_identifier = "aws-eks-dev-use1":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 3:
`  availability_zones = ["us-east-1a", "us-east-1b"]`

availability_zones = ["us-east-1a", "us-:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 4:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 5:
``

---

Line 6:
`module "network" {`

module "network" {:
Terraform module call

runtime:
reusable infra unit

dependency:
terraform graph

failure:
apply order break
---

Line 7:
`  source = "../../../modules/network"`

source = "../../../modules/network":
module path

runtime:
where .tf module lives

dependency:
terraform init

failure:
not found → init fail
---

Line 8:
``

---

Line 9:
`  cluster_identifier   = local.cluster_identifier`

cluster_identifier   = local.cluster_ide:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 10:
`  cidr_block           = "10.44.0.0/16"`

cidr_block           = "10.44.0.0/16":
VPC CIDR

runtime:
IPv4 space for VPC

dependency:
subnets must fit inside

failure:
overlap → routing break
---

Line 11:
`  availability_zones   = local.availability_zones`

availability_zones   = local.availabilit:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 12:
`  private_subnet_cidrs = ["10.44.0.0/20", "10.44.16.0/20"]`

private_subnet_cidrs = ["10.44.0.0/20", :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 13:
`  public_subnet_cidrs  = ["10.44.48.0/22", "10.44.52.0/22"]`

public_subnet_cidrs  = ["10.44.48.0/22",:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 14:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 15:
``

---

Line 16:
`module "eks_cluster" {`

module "eks_cluster" {:
Terraform module call

runtime:
reusable infra unit

dependency:
terraform graph

failure:
apply order break
---

Line 17:
`  source = "../../../modules/eks-cluster"`

source = "../../../modules/eks-cluster":
module path

runtime:
where .tf module lives

dependency:
terraform init

failure:
not found → init fail
---

Line 18:
``

---

Line 19:
`  cluster_identifier      = local.cluster_identifier`

cluster_identifier      = local.cluster_:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
`  kubernetes_version      = "1.30"`

kubernetes_version      = "1.30":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 21:
`  vpc_id                  = module.network.vpc_id`

vpc_id                  = module.network:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`  subnet_ids              = module.network.private_subnet_ids`

subnet_ids              = module.network:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`  endpoint_public_access  = true`

endpoint_public_access  = true:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 24:
`  endpoint_private_access = true`

endpoint_private_access = true:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 25:
``

---

Line 26:
`  node_groups = {`

node_groups = {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 27:
`    platform-spot = {`

platform-spot = {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 28:
`      instance_types = ["m6i.large", "m5.large"]`

instance_types = ["m6i.large", "m5.large:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 29:
`      desired_size   = 2`

desired_size   = 2:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 30:
`      min_size       = 1`

min_size       = 1:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 31:
`      max_size       = 3`

max_size       = 3:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 32:
`      capacity_type  = "SPOT"`

capacity_type  = "SPOT":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 33:
`      labels = {`

labels = {:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 34:
`        "platform.runtime/tier"    = "platform"`

"platform.runtime/tier"    = "platform":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 35:
`        "platform.runtime/capacity" = "spot"`

"platform.runtime/capacity" = "spot":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 36:
`      }`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 37:
`    }`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 38:
`  }`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 39:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 40:
``

---

Line 41:
`output "cluster_identifier" {`

output "cluster_identifier" {:
Terraform output

runtime:
exported value after apply

dependency:
kubeconfig/CI consumers

failure:
missing output → no wiring
---

Line 42:
`  value = module.eks_cluster.cluster_name`

value = module.eks_cluster.cluster_name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 43:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 44:
``

---

Line 45:
`output "cluster_endpoint" {`

output "cluster_endpoint" {:
Terraform output

runtime:
exported value after apply

dependency:
kubeconfig/CI consumers

failure:
missing output → no wiring
---

Line 46:
`  value     = module.eks_cluster.cluster_endpoint`

value     = module.eks_cluster.cluster_e:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 47:
`  sensitive = true`

sensitive = true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 48:
`}`

}:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---
