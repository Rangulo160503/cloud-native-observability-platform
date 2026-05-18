module "network" {
  source = "../../../modules/network"

  cluster_identifier   = var.cluster_identifier
  cidr_block           = var.vpc_cidr_block
  availability_zones   = var.availability_zones
  private_subnet_cidrs = ["10.40.0.0/20", "10.40.16.0/20", "10.40.32.0/20"]
  public_subnet_cidrs  = ["10.40.48.0/22", "10.40.52.0/22", "10.40.56.0/22"]
}

module "eks_cluster" {
  source = "../../../modules/eks-cluster"

  cluster_identifier      = var.cluster_identifier
  kubernetes_version      = var.kubernetes_version
  vpc_id                  = module.network.vpc_id
  subnet_ids              = module.network.private_subnet_ids
  endpoint_public_access  = false
  endpoint_private_access = true

  node_groups = {
    platform = {
      instance_types = ["m6i.large"]
      desired_size   = 3
      min_size       = 3
      max_size       = 6
      capacity_type  = "ON_DEMAND"
      labels = {
        "platform.runtime/tier"      = "platform"
        "platform.runtime/node-pool" = "platform"
      }
    }
    observability = {
      instance_types = ["m6i.xlarge"]
      desired_size   = 2
      min_size       = 2
      max_size       = 4
      capacity_type  = "ON_DEMAND"
      labels = {
        "platform.runtime/tier"      = "observability"
        "platform.runtime/node-pool" = "observability"
      }
    }
  }
}

module "iam_foundations" {
  source = "../../../modules/iam-foundations"

  cluster_identifier = var.cluster_identifier
  oidc_provider_arn  = module.eks_cluster.oidc_provider_arn
  oidc_provider_url  = module.eks_cluster.oidc_provider_url

  irsa_roles = {
    otel-collector-gateway = {
      namespace       = "platform-otel-system"
      service_account = "otel-collector-gateway"
      policy_arns     = ["arn:aws:iam::aws:policy/CloudWatchAgentServerPolicy"]
    }
    cluster-runtime-observability = {
      namespace       = "platform-observability"
      service_account = "cluster-runtime-observability"
      policy_arns     = []
    }
    argocd-application-controller = {
      namespace       = "argocd"
      service_account = "argocd-application-controller"
      policy_arns     = []
    }
  }
}
