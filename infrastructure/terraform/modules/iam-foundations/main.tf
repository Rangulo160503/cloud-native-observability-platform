locals {  oidc_provider_id = replace(var.oidc_provider_url, "https://", "")

  base_tags = merge(var.tags, {
    "platform"                            = "observability-runtime"
    "layer"                               = "infrastructure"
    "module"                              = "iam-foundations"
    "platform.runtime/cluster-identifier" = var.cluster_identifier
  })
}

data "aws_iam_policy_document" "irsa_assume" {
  for_each = var.irsa_roles

  statement {
    actions = ["sts:AssumeRoleWithWebIdentity"]

    principals {
      type        = "Federated"
      identifiers = [var.oidc_provider_arn]
    }

    condition {
      test     = "StringEquals"
      variable = "${local.oidc_provider_id}:sub"
      values   = ["system:serviceaccount:${each.value.namespace}:${each.value.service_account}"]
    }

    condition {
      test     = "StringEquals"
      variable = "${local.oidc_provider_id}:aud"
      values   = ["sts.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "irsa" {
  for_each = var.irsa_roles

  name               = "${var.cluster_identifier}-irsa-${each.key}"
  assume_role_policy = data.aws_iam_policy_document.irsa_assume[each.key].json

  tags = merge(local.base_tags, {
    "platform.runtime/k8s-namespace"       = each.value.namespace
    "platform.runtime/k8s-service-account" = each.value.service_account
  })
}

resource "aws_iam_role_policy_attachment" "irsa" {
  for_each = {
    for pair in flatten([
      for role_key, role in var.irsa_roles : [
        for policy_arn in role.policy_arns : {
          key        = "${role_key}-${policy_arn}"
          role_key   = role_key
          policy_arn = policy_arn
        }
      ]
    ]) : pair.key => pair
  }

  role       = aws_iam_role.irsa[each.value.role_key].name
  policy_arn = each.value.policy_arn
}
