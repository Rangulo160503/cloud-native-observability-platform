# oci-prod

oci-prod:
OCI production overlay slot

purpose:
OKE-specific kustomize deltas

runtime:
patch for oci-oke-prod-iad clusters

dependency:
base/; terraform oke module when active

future:
OCI IAM annotations

failure:
OCI prod cluster missing platform labels
