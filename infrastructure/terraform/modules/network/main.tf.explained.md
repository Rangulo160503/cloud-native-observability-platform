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
`    "platform"               = "observability-runtime"`

"platform"               = "observabilit:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 4:
`    "layer"                  = "infrastructure"`

"layer"                  = "infrastructu:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 5:
`    "module"                 = "network"`

"module"                 = "network":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 6:
`    "platform.runtime/owner" = "platform-engineering"`

"platform.runtime/owner" = "platform-eng:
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
`resource "aws_vpc" "this" {`

resource "aws_vpc" "this" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 11:
`  cidr_block           = var.cidr_block`

cidr_block           = var.cidr_block:
VPC CIDR

runtime:
IPv4 space for VPC

dependency:
subnets must fit inside

failure:
overlap → routing break
---

Line 12:
`  enable_dns_hostnames = true`

enable_dns_hostnames = true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 13:
`  enable_dns_support   = true`

enable_dns_support   = true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 14:
``

---

Line 15:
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

Line 16:
`    Name = "${var.cluster_identifier}-vpc"`

Name = "${var.cluster_identifier}-vpc":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 17:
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
`resource "aws_internet_gateway" "this" {`

resource "aws_internet_gateway" "this" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 21:
`  vpc_id = aws_vpc.this.id`

vpc_id = aws_vpc.this.id:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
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

Line 23:
`    Name = "${var.cluster_identifier}-igw"`

Name = "${var.cluster_identifier}-igw":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 24:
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

Line 25:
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

Line 26:
``

---

Line 27:
`resource "aws_subnet" "public" {`

resource "aws_subnet" "public" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 28:
`  count                   = length(var.public_subnet_cidrs)`

count                   = length(var.pub:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 29:
`  vpc_id                  = aws_vpc.this.id`

vpc_id                  = aws_vpc.this.i:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 30:
`  cidr_block              = var.public_subnet_cidrs[count.index]`

cidr_block              = var.public_sub:
VPC CIDR

runtime:
IPv4 space for VPC

dependency:
subnets must fit inside

failure:
overlap → routing break
---

Line 31:
`  availability_zone       = var.availability_zones[count.index]`

availability_zone       = var.availabili:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 32:
`  map_public_ip_on_launch = true`

map_public_ip_on_launch = true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 33:
``

---

Line 34:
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

Line 35:
`    Name                                                       = "${var.cluster_identifier}-public-${count.index}"`

Name                                    :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 36:
`    "kubernetes.io/role/elb"                                   = "1"`

"kubernetes.io/role/elb"                :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 37:
`    "kubernetes.io/cluster/${var.cluster_identifier}"          = "shared"`

"kubernetes.io/cluster/${var.cluster_ide:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 38:
`    "platform.runtime/tier"                                    = "public"`

"platform.runtime/tier"                 :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 39:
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

Line 40:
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

Line 41:
``

---

Line 42:
`resource "aws_subnet" "private" {`

resource "aws_subnet" "private" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 43:
`  count             = length(var.private_subnet_cidrs)`

count             = length(var.private_s:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 44:
`  vpc_id            = aws_vpc.this.id`

vpc_id            = aws_vpc.this.id:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 45:
`  cidr_block        = var.private_subnet_cidrs[count.index]`

cidr_block        = var.private_subnet_c:
VPC CIDR

runtime:
IPv4 space for VPC

dependency:
subnets must fit inside

failure:
overlap → routing break
---

Line 46:
`  availability_zone = var.availability_zones[count.index]`

availability_zone = var.availability_zon:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 47:
``

---

Line 48:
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

Line 49:
`    Name                                                       = "${var.cluster_identifier}-private-${count.index}"`

Name                                    :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 50:
`    "kubernetes.io/role/internal-elb"                          = "1"`

"kubernetes.io/role/internal-elb"       :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 51:
`    "kubernetes.io/cluster/${var.cluster_identifier}"          = "shared"`

"kubernetes.io/cluster/${var.cluster_ide:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 52:
`    "platform.runtime/tier"                                    = "private"`

"platform.runtime/tier"                 :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 53:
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

Line 54:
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

Line 55:
``

---

Line 56:
`resource "aws_eip" "nat" {`

resource "aws_eip" "nat" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 57:
`  count  = length(var.public_subnet_cidrs)`

count  = length(var.public_subnet_cidrs):
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 58:
`  domain = "vpc"`

domain = "vpc":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 59:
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

Line 60:
`    Name = "${var.cluster_identifier}-nat-eip-${count.index}"`

Name = "${var.cluster_identifier}-nat-ei:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 61:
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

Line 62:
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

Line 63:
``

---

Line 64:
`resource "aws_nat_gateway" "this" {`

resource "aws_nat_gateway" "this" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 65:
`  count         = length(var.public_subnet_cidrs)`

count         = length(var.public_subnet:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 66:
`  allocation_id = aws_eip.nat[count.index].id`

allocation_id = aws_eip.nat[count.index]:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 67:
`  subnet_id     = aws_subnet.public[count.index].id`

subnet_id     = aws_subnet.public[count.:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 68:
``

---

Line 69:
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

Line 70:
`    Name = "${var.cluster_identifier}-nat-${count.index}"`

Name = "${var.cluster_identifier}-nat-${:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 71:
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

Line 72:
``

---

Line 73:
`  depends_on = [aws_internet_gateway.this]`

depends_on = [aws_internet_gateway.this]:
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
`resource "aws_route_table" "public" {`

resource "aws_route_table" "public" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 77:
`  vpc_id = aws_vpc.this.id`

vpc_id = aws_vpc.this.id:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 78:
`  route {`

route {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 79:
`    cidr_block = "0.0.0.0/0"`

cidr_block = "0.0.0.0/0":
VPC CIDR

runtime:
IPv4 space for VPC

dependency:
subnets must fit inside

failure:
overlap → routing break
---

Line 80:
`    gateway_id = aws_internet_gateway.this.id`

gateway_id = aws_internet_gateway.this.i:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 81:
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

Line 82:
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

Line 83:
`    Name = "${var.cluster_identifier}-public-rt"`

Name = "${var.cluster_identifier}-public:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 84:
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

Line 85:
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

Line 86:
``

---

Line 87:
`resource "aws_route_table_association" "public" {`

resource "aws_route_table_association" ":
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 88:
`  count          = length(aws_subnet.public)`

count          = length(aws_subnet.publi:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 89:
`  subnet_id      = aws_subnet.public[count.index].id`

subnet_id      = aws_subnet.public[count:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 90:
`  route_table_id = aws_route_table.public.id`

route_table_id = aws_route_table.public.:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 91:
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

Line 92:
``

---

Line 93:
`resource "aws_route_table" "private" {`

resource "aws_route_table" "private" {:
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 94:
`  count  = length(aws_subnet.private)`

count  = length(aws_subnet.private):
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 95:
`  vpc_id = aws_vpc.this.id`

vpc_id = aws_vpc.this.id:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 96:
`  route {`

route {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 97:
`    cidr_block     = "0.0.0.0/0"`

cidr_block     = "0.0.0.0/0":
VPC CIDR

runtime:
IPv4 space for VPC

dependency:
subnets must fit inside

failure:
overlap → routing break
---

Line 98:
`    nat_gateway_id = aws_nat_gateway.this[count.index].id`

nat_gateway_id = aws_nat_gateway.this[co:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 99:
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

Line 100:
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

Line 101:
`    Name = "${var.cluster_identifier}-private-rt-${count.index}"`

Name = "${var.cluster_identifier}-privat:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 102:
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

Line 103:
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

Line 104:
``

---

Line 105:
`resource "aws_route_table_association" "private" {`

resource "aws_route_table_association" ":
attribute upsert

runtime:
cluster/env/cloud tags

dependency:
all signals

failure:
backend can't slice
---

Line 106:
`  count          = length(aws_subnet.private)`

count          = length(aws_subnet.priva:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 107:
`  subnet_id      = aws_subnet.private[count.index].id`

subnet_id      = aws_subnet.private[coun:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 108:
`  route_table_id = aws_route_table.private[count.index].id`

route_table_id = aws_route_table.private:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 109:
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
