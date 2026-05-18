# scenario-01-traces-not-exported

scenario-01-traces-not-exported:
backend export break lab

purpose:
gateway cannot reach OTLP backend acceptor

runtime:
apply break manifests; traces stall in gateway queue

dependency:
working gateway and backend Services

future:
break.yaml fix.yaml runbook.md

failure:
false negative: think SDK broken while export dead
