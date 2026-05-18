locals {
  cluster_identifier = "aws-eks-dev-use1"
  availability_zones = ["us-east-1a", "us-east-1b"]
}

module "network" {
  source = "../../../modules/network"

  cluster_identifier   = local.cluster_identifier
  cidr_block           = "10.44.0.0/16"
  availability_zones   = local.availability_zones
  private_subnet_cidrs = ["10.44.0.0/20", "10.44.16.0/20"]
  public_subnet_cidrs  = ["10.44.48.0/22", "10.44.52.0/22"]
}

module "eks_cluster" {
  source = "../../../modules/eks-cluster"

  cluster_identifier      = local.cluster_identifier
  kubernetes_version      = "1.30"
  vpc_id                  = module.network.vpc_id
  subnet_ids              = module.network.private_subnet_ids
  endpoint_public_access  = true
  endpoint_private_access = true

  node_groups = {
    platform-spot = {
      instance_types = ["m6i.large", "m5.large"]
      desired_size   = 2
      min_size       = 1
      max_size       = 3
      capacity_type  = "SPOT"
      labels = {
        "platform.runtime/tier"    = "platform"
        "platform.runtime/capacity" = "spot"
      }
    }
  }
}

output "cluster_identifier" {
  value = module.eks_cluster.cluster_name
}

output "cluster_endpoint" {
  value     = module.eks_cluster.cluster_endpoint
  sensitive = true
}
