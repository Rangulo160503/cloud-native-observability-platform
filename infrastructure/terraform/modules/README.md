# modules

modules:
shared Terraform modules library

purpose:
network, eks, iam, storage, aks, oke

runtime:
called from live roots

dependency:
provider versions from caller

future:
extract service mesh VPC module

failure:
live root plan fails on missing module output
