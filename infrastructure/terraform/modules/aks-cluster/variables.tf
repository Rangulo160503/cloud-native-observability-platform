variable "cluster_identifier" {
  type        = string
}

variable "resource_group_name" {
  type        = string
}

variable "location" {
  type        = string
  default     = "westeurope"
}

variable "kubernetes_version" {
  type        = string
  default     = "1.30"
}

variable "vnet_subnet_id" {
  type        = string
}

variable "default_node_pool" {
  type = object({
    name        = string
    vm_size     = string
    node_count  = number
    min_count   = optional(number)
    max_count   = optional(number)
  })
  default = {
    name       = "system"
    vm_size    = "Standard_D2s_v5"
    node_count = 2
  }
}

variable "tags" {
  type        = map(string)
  default     = {}
}
