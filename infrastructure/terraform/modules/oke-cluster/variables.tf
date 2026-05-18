variable "cluster_identifier" {
  type        = string
}

variable "compartment_id" {
  type        = string
}

variable "vcn_id" {
  type        = string
}

variable "kubernetes_version" {
  type        = string
  default     = "v1.30.1"
}

variable "subnet_ids" {
  type = object({
    api      = string
    services = string
    nodes    = string
  })
}

variable "node_pool" {
  type = object({
    name           = string
    node_shape     = string
    size           = number
  })
  default = {
    name       = "platform"
    node_shape = "VM.Standard.E4.Flex"
    size       = 2
  }
}

variable "tags" {
  type        = map(string)
  default     = {}
}
