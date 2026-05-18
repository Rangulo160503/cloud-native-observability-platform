locals {
  cluster_identifier = "aws-eks-stage-use1"
  availability_zones = ["us-east-1a", "us-east-1b"]
}

module "network" {
  source = "../../../modules/network"

  cluster_identifier   = local.cluster_identifier
  cidr_block           = "10.42.0.0/16"
  availability_zones   = local.availability_zones
  private_subnet_cidrs = ["10.42.0.0/20", "10.42.16.0/20"]
  public_subnet_cidrs  = ["10.42.48.0/22", "10.42.52.0/22"]
}

module "eks_cluster" {
  source = "../../../modules/eks-cluster"

  cluster_identifier      = local.cluster_identifier
  kubernetes_version      = "1.30"
  vpc_id                  = module.network.vpc_id
  subnet_ids              = module.network.private_subnet_ids
  endpoint_public_access  = false
  endpoint_private_access = true

  node_groups = {
    platform = {
      instance_types = ["m6i.large"]
      desired_size   = 2
      min_size       = 2
      max_size       = 3
      capacity_type  = "ON_DEMAND"
      labels = {
        "platform.runtime/tier" = "platform"
      }
    }
  }
}

module "iam_foundations" {
  source = "../../../modules/iam-foundations"

  cluster_identifier = local.cluster_identifier
  oidc_provider_arn  = module.eks_cluster.oidc_provider_arn
  oidc_provider_url  = module.eks_cluster.oidc_provider_url

  irsa_roles = {
    otel-collector-gateway = {
      namespace       = "platform-otel-system"
      service_account = "otel-collector-gateway"
      policy_arns     = []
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

output "irsa_role_arns" {
  value = module.iam_foundations.irsa_role_arns
}
