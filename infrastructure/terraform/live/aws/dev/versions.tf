terraform {
  required_version = ">= 1.6.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 5.40"
    }
    tls = {
      source  = "hashicorp/tls"
      version = ">= 4.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"

  default_tags {
    tags = {
      "platform"                              = "observability-runtime"
      "platform.runtime/env"                  = "dev"
      "platform.runtime/cluster-identifier"   = "aws-eks-dev-use1"
      "platform.runtime/owner"                = "platform-engineering"
      "platform.runtime/managed-by"           = "terraform"
    }
  }
}
