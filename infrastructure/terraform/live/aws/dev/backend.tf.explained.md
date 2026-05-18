# backend.tf — line parse

Source: `backend.tf`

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
`  backend "s3" {`

backend "s3" {:
remote state config

runtime:
S3+Dynamo lock

dependency:
terraform init

failure:
local state fork risk
---

Line 3:
`    bucket         = "platform-observability-dev-state"`

bucket         = "platform-observability:
S3 state bucket

runtime:
stores terraform.tfstate

dependency:
AWS S3

failure:
wrong bucket → wrong env state
---

Line 4:
`    key            = "live/aws/dev/terraform.tfstate"`

key            = "live/aws/dev/terraform:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 5:
`    region         = "us-east-1"`

region         = "us-east-1":
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 6:
`    dynamodb_table = "platform-observability-tf-locks"`

dynamodb_table = "platform-observability:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 7:
`    encrypt        = true`

encrypt        = true:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 8:
`    kms_key_id     = "alias/platform-observability-storage"`

kms_key_id     = "alias/platform-observa:
statement

runtime:
structural/config line

dependency:
parent block

failure:
syntax error at load
---

Line 9:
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

Line 10:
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
