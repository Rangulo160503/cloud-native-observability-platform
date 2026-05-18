# network

network:
VPC fabric module

purpose:
VPC, subnets, IGW, NAT, routes

runtime:
private subnets → EKS nodes

dependency:
availability_zones, cidr inputs

future:
transit gateway attachment

failure:
nodes without egress; LB pending
