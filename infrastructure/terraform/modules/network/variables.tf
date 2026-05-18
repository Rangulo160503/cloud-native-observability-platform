variable "cluster_identifier" {
  type        = string
}

variable "cidr_block" {
  type        = string
  default     = "10.40.0.0/16"
}

variable "availability_zones" {
  type        = list(string)
  default     = ["us-east-1a", "us-east-1b", "us-east-1c"]
}

variable "private_subnet_cidrs" {
  type        = list(string)
  default     = ["10.40.0.0/20", "10.40.16.0/20", "10.40.32.0/20"]
}

variable "public_subnet_cidrs" {
  type        = list(string)
  default     = ["10.40.48.0/22", "10.40.52.0/22", "10.40.56.0/22"]
}

variable "tags" {
  type        = map(string)
  default     = {}
}
