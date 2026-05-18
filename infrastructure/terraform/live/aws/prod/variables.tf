variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "cluster_identifier" {
  type    = string
  default = "aws-eks-prod-use1"
}

variable "kubernetes_version" {
  type    = string
  default = "1.30"
}

variable "vpc_cidr_block" {
  type    = string
  default = "10.40.0.0/16"
}

variable "availability_zones" {
  type    = list(string)
  default = ["us-east-1a", "us-east-1b", "us-east-1c"]
}
