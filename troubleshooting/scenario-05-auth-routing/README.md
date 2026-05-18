# scenario-05-auth-routing

scenario-05-auth-routing:
identity auth routing lab

purpose:
JWT audience or client mismatch

runtime:
401 on service calls; no traces from gateway

dependency:
identity clients and realms

future:
token expiry drills

failure:
authenticated traffic never reaches ingestion
