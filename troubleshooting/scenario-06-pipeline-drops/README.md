# scenario-06-pipeline-drops

scenario-06-pipeline-drops:
collector memory_limiter lab

purpose:
limit too low → drops under burst

runtime:
agent/gateway restarts or span loss

dependency:
memory limits in helm values

future:
load test scripts

failure:
missing traces only under load
