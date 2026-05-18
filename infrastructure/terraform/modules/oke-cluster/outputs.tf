output "cluster_name" {
  value       = var.cluster_identifier
}

output "cluster_endpoint" {
  value       = null
}

output "kubeconfig_command_hint" {
  value       = "oci ce cluster create-kubeconfig --cluster-id <cluster-ocid> --file ~/.kube/config --region <region>"
}
