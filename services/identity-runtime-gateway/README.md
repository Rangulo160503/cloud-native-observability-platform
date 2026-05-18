# identity-runtime-gateway

identity-runtime-gateway:
identity gateway service source slot

purpose:
thin wrapper if custom IdP glue needed

runtime:
most logic in Keycloak chart

dependency:
identity/realms

future:
custom login extensions

failure:
duplicate with helm chart only deployment
