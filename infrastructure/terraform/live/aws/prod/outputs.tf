output "cluster_identifier" {
  value = module.eks_cluster.cluster_name
}

output "cluster_endpoint" {
  value     = module.eks_cluster.cluster_endpoint
  sensitive = true
}

output "oidc_provider_arn" {
  value = module.eks_cluster.oidc_provider_arn
}

output "vpc_id" {
  value = module.network.vpc_id
}

output "private_subnet_ids" {
  value = module.network.private_subnet_ids
}

output "irsa_role_arns" {
  value = module.iam_foundations.irsa_role_arns
}

output "kubeconfig_command_hint" {
  value       = "aws eks update-kubeconfig --name ${var.cluster_identifier} --region ${var.aws_region}"
}
