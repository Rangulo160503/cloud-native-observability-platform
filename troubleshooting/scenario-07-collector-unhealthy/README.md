# scenario-07-collector-unhealthy

scenario-07-collector-unhealthy:
collector health probe lab

purpose:
health_check extension misbound

runtime:
DaemonSet/Deployment NotReady

dependency:
agent/gateway pods

future:
probe path/port mismatches

failure:
no node collection; cascading unready
