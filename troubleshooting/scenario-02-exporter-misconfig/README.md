# scenario-02-exporter-misconfig

scenario-02-exporter-misconfig:
exporter endpoint misconfig lab

purpose:
wrong BACKEND_OTLP_ENDPOINT or TLS flags

runtime:
collector retry exhaustion then drop

dependency:
gateway configmap env

future:
tls rotate drills

failure:
sporadic trace loss after helm upgrade
