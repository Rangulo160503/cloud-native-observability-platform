# oci

oci:
OCI live root slot

purpose:
OKE cluster provisioning entry

runtime:
oci-oke-prod-iad when activated

dependency:
modules/oke-cluster stub→active

future:
OCI VCN native pod networking

failure:
no OKE target for oci-prod overlay
