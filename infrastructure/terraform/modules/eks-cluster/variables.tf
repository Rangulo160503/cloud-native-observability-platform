variable "cluster_identifier" {
  type        = string
}

variable "kubernetes_version" {
  type        = string
  default     = "1.30"
}

variable "vpc_id" {
  type        = string
}

variable "subnet_ids" {
  type        = list(string)
}

variable "endpoint_public_access" {
  type        = bool
  default     = false
}

variable "endpoint_private_access" {
  type        = bool
  default     = true
}

variable "node_groups" {
  type = map(object({
    instance_types = list(string)
    desired_size   = number
    min_size       = number
    max_size       = number
    capacity_type  = string
    labels         = optional(map(string), {})
  }))
  default = {
    platform = {
      instance_types = ["m6i.large"]
      desired_size   = 2
      min_size       = 2
      max_size       = 4
      capacity_type  = "ON_DEMAND"
      labels = {
        "platform.runtime/tier" = "platform"
      }
    }
  }
}

variable "tags" {
  type        = map(string)
  default     = {}
}
