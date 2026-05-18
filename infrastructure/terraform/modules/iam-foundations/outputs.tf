output "irsa_role_arns" {
  value = {
    for k, r in aws_iam_role.irsa : k => r.arn
  }
}

output "irsa_role_names" {
  value = {
    for k, r in aws_iam_role.irsa : k => r.name
  }
}
