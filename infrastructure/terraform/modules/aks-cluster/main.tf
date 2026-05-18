locals {
  base_tags = merge(var.tags, {
    "platform"                            = "observability-runtime"
    "layer"                               = "infrastructure"
    "module"                              = "aks-cluster"
    "platform.runtime/cluster-identifier" = var.cluster_identifier
  })
}
