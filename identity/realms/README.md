# realms

realms:
Keycloak realm JSON boundary

purpose:
realm structure: clients, roles, flows

runtime:
mounted into realm-import ConfigMap

dependency:
identity-runtime-gateway chart

future:
per-environment realm variants

failure:
default master-only realm; wrong audiences
