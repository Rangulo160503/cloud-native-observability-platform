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
`  base_tags = merge(var.tags, {`

base_tags = merge(var.tags, {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 3:
`    "platform"                            = "observability-runtime"`

"platform"                            = :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 4:
`    "layer"                               = "infrastructure"`

"layer"                               = :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 5:
`    "module"                              = "eks-cluster"`

"module"                              = :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 6:
`    "platform.runtime/cluster-identifier" = var.cluster_identifier`

"platform.runtime/cluster-identifier" = :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
`  })`

}):
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 8:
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

Line 9:
``

---

Line 10:
`data "aws_iam_policy_document" "cluster_assume" {`

data "aws_iam_policy_document" "cluster_:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 11:
`  statement {`

statement {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 12:
`    actions = ["sts:AssumeRole"]`

actions = ["sts:
key `actions = ["sts`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 13:
`    principals {`

principals {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 14:
`      type        = "Service"`

type        = "Service":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 15:
`      identifiers = ["eks.amazonaws.com"]`

identifiers = ["eks.amazonaws.com"]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 16:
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

Line 17:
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

Line 18:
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

Line 19:
``

---

Line 20:
`resource "aws_iam_role" "cluster" {`

resource "aws_iam_role" "cluster" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 21:
`  name               = "${var.cluster_identifier}-cluster-role"`

name               = "${var.cluster_iden:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 22:
`  assume_role_policy = data.aws_iam_policy_document.cluster_assume.json`

assume_role_policy = data.aws_iam_policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`  tags               = local.base_tags`

tags               = local.base_tags:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 24:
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

Line 25:
``

---

Line 26:
`resource "aws_iam_role_policy_attachment" "cluster_AmazonEKSClusterPolicy" {`

resource "aws_iam_role_policy_attachment:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 27:
`  role       = aws_iam_role.cluster.name`

role       = aws_iam_role.cluster.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 28:
`  policy_arn = "arn:aws:iam::aws:policy/AmazonEKSClusterPolicy"`

policy_arn = "arn:
key `policy_arn = "arn`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 29:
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

Line 30:
``

---

Line 31:
`resource "aws_eks_cluster" "this" {`

resource "aws_eks_cluster" "this" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 32:
`  name     = var.cluster_identifier`

name     = var.cluster_identifier:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 33:
`  role_arn = aws_iam_role.cluster.arn`

role_arn = aws_iam_role.cluster.arn:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 34:
`  version  = var.kubernetes_version`

version  = var.kubernetes_version:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 35:
``

---

Line 36:
`  vpc_config {`

vpc_config {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 37:
`    subnet_ids              = var.subnet_ids`

subnet_ids              = var.subnet_ids:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 38:
`    endpoint_public_access  = var.endpoint_public_access`

endpoint_public_access  = var.endpoint_p:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 39:
`    endpoint_private_access = var.endpoint_private_access`

endpoint_private_access = var.endpoint_p:
host:port bind or target

runtime:
listen or dial address

dependency:
network path

failure:
refused/timeout
---

Line 40:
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

Line 41:
``

---

Line 42:
`  tags = local.base_tags`

tags = local.base_tags:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 43:
``

---

Line 44:
`  depends_on = [`

depends_on = [:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 45:
`    aws_iam_role_policy_attachment.cluster_AmazonEKSClusterPolicy,`

aws_iam_role_policy_attachment.cluster_A:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 46:
`  ]`

]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 47:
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

Line 48:
``

---

Line 49:
`data "tls_certificate" "oidc" {`

data "tls_certificate" "oidc" {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 50:
`  url = aws_eks_cluster.this.identity[0].oidc[0].issuer`

url = aws_eks_cluster.this.identity[0].o:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 51:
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

Line 52:
``

---

Line 53:
`resource "aws_iam_openid_connect_provider" "oidc" {`

resource "aws_iam_openid_connect_provide:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 54:
`  url             = aws_eks_cluster.this.identity[0].oidc[0].issuer`

url             = aws_eks_cluster.this.i:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 55:
`  client_id_list = ["sts.amazonaws.com"]`

client_id_list = ["sts.amazonaws.com"]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 56:
`  thumbprint_list = [data.tls_certificate.oidc.certificates[0].sha1_fingerprint]`

thumbprint_list = [data.tls_certificate.:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 57:
`  tags            = local.base_tags`

tags            = local.base_tags:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 58:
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

Line 59:
``

---

Line 60:
`data "aws_iam_policy_document" "node_assume" {`

data "aws_iam_policy_document" "node_ass:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 61:
`  statement {`

statement {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 62:
`    actions = ["sts:AssumeRole"]`

actions = ["sts:
key `actions = ["sts`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 63:
`    principals {`

principals {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 64:
`      type        = "Service"`

type        = "Service":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 65:
`      identifiers = ["ec2.amazonaws.com"]`

identifiers = ["ec2.amazonaws.com"]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 66:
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

Line 67:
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

Line 68:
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

Line 69:
``

---

Line 70:
`resource "aws_iam_role" "node" {`

resource "aws_iam_role" "node" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 71:
`  name               = "${var.cluster_identifier}-node-role"`

name               = "${var.cluster_iden:
object name

runtime:
unique within namespace/kind

dependency:
etcd key path

failure:
wrong name → wrong target
---

Line 72:
`  assume_role_policy = data.aws_iam_policy_document.node_assume.json`

assume_role_policy = data.aws_iam_policy:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 73:
`  tags               = local.base_tags`

tags               = local.base_tags:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 74:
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

Line 75:
``

---

Line 76:
`resource "aws_iam_role_policy_attachment" "node_AmazonEKSWorkerNodePolicy" {`

resource "aws_iam_role_policy_attachment:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 77:
`  role       = aws_iam_role.node.name`

role       = aws_iam_role.node.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 78:
`  policy_arn = "arn:aws:iam::aws:policy/AmazonEKSWorkerNodePolicy"`

policy_arn = "arn:
key `policy_arn = "arn`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 79:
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

Line 80:
``

---

Line 81:
`resource "aws_iam_role_policy_attachment" "node_AmazonEKS_CNI_Policy" {`

resource "aws_iam_role_policy_attachment:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 82:
`  role       = aws_iam_role.node.name`

role       = aws_iam_role.node.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 83:
`  policy_arn = "arn:aws:iam::aws:policy/AmazonEKS_CNI_Policy"`

policy_arn = "arn:
key `policy_arn = "arn`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 84:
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

Line 85:
``

---

Line 86:
`resource "aws_iam_role_policy_attachment" "node_AmazonEC2ContainerRegistryReadOnly" {`

resource "aws_iam_role_policy_attachment:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 87:
`  role       = aws_iam_role.node.name`

role       = aws_iam_role.node.name:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 88:
`  policy_arn = "arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly"`

policy_arn = "arn:
key `policy_arn = "arn`

runtime:
see parent block in source file

dependency:
varies by block

failure:
invalid value → config reject or silent misconfig
---

Line 89:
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

Line 90:
``

---

Line 91:
`resource "aws_eks_node_group" "this" {`

resource "aws_eks_node_group" "this" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 92:
`  for_each = var.node_groups`

for_each = var.node_groups:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 93:
``

---

Line 94:
`  cluster_name    = aws_eks_cluster.this.name`

cluster_name    = aws_eks_cluster.this.n:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 95:
`  node_group_name = each.key`

node_group_name = each.key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 96:
`  node_role_arn   = aws_iam_role.node.arn`

node_role_arn   = aws_iam_role.node.arn:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 97:
`  subnet_ids      = var.subnet_ids`

subnet_ids      = var.subnet_ids:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 98:
`  capacity_type   = each.value.capacity_type`

capacity_type   = each.value.capacity_ty:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 99:
`  instance_types  = each.value.instance_types`

instance_types  = each.value.instance_ty:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 100:
``

---

Line 101:
`  scaling_config {`

scaling_config {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 102:
`    desired_size = each.value.desired_size`

desired_size = each.value.desired_size:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 103:
`    min_size     = each.value.min_size`

min_size     = each.value.min_size:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 104:
`    max_size     = each.value.max_size`

max_size     = each.value.max_size:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 105:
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

Line 106:
``

---

Line 107:
`  labels = each.value.labels`

labels = each.value.labels:
selector metadata

runtime:
used by controllers and policies

dependency:
ApplicationSet / NP / Services

failure:
missing label → generator skip
---

Line 108:
``

---

Line 109:
`  tags = merge(local.base_tags, {`

tags = merge(local.base_tags, {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 110:
`    "platform.runtime/node-group" = each.key`

"platform.runtime/node-group" = each.key:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 111:
`  })`

}):
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 112:
``

---

Line 113:
`  depends_on = [`

depends_on = [:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 114:
`    aws_iam_role_policy_attachment.node_AmazonEKSWorkerNodePolicy,`

aws_iam_role_policy_attachment.node_Amaz:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 115:
`    aws_iam_role_policy_attachment.node_AmazonEKS_CNI_Policy,`

aws_iam_role_policy_attachment.node_Amaz:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 116:
`    aws_iam_role_policy_attachment.node_AmazonEC2ContainerRegistryReadOnly,`

aws_iam_role_policy_attachment.node_Amaz:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 117:
`  ]`

]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 118:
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
