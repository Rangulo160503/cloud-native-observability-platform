variable "bucket_name" {
  type        = string
}

variable "kms_key_alias" {
  type        = string
  default     = "alias/platform-observability-storage"
}

variable "enable_versioning" {
  type        = bool
  default     = true
}

variable "tags" {
  type        = map(string)
  default     = {}
}
