# versions.tf — line parse

Source: `versions.tf`

Line 1:
`terraform {`

terraform {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 2:
`  required_version = ">= 1.6.0"`

required_version = ">= 1.6.0":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 3:
``

---

Line 4:
`  required_providers {`

required_providers {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 5:
`    aws = {`

aws = {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 6:
`      source  = "hashicorp/aws"`

source  = "hashicorp/aws":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
`      version = ">= 5.40"`

version = ">= 5.40":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 8:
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

Line 9:
`    tls = {`

tls = {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 10:
`      source  = "hashicorp/tls"`

source  = "hashicorp/tls":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 11:
`      version = ">= 4.0"`

version = ">= 4.0":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 12:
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

Line 13:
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
`provider "aws" {`

provider "aws" {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 17:
`  region = "us-east-1"`

region = "us-east-1":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 18:
``

---

Line 19:
`  default_tags {`

default_tags {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 20:
`    tags = {`

tags = {:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 21:
`      "platform"                              = "observability-runtime"`

"platform"                              :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 22:
`      "platform.runtime/env"                  = "dev"`

"platform.runtime/env"                  :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 23:
`      "platform.runtime/cluster-identifier"   = "aws-eks-dev-use1"`

"platform.runtime/cluster-identifier"   :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 24:
`      "platform.runtime/owner"                = "platform-engineering"`

"platform.runtime/owner"                :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 25:
`      "platform.runtime/managed-by"           = "terraform"`

"platform.runtime/managed-by"           :
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 26:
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

Line 27:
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

Line 28:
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
