# identity-runtime-gateway

identity-runtime-gateway:
identity configuration root

purpose:
Keycloak realm and OAuth client definitions

runtime:
realm import on identity-runtime-gateway start

dependency:
deployment identity chart; platform-identity ns

future:
federation; step-up auth

failure:
service-to-service JWT issuance fails
