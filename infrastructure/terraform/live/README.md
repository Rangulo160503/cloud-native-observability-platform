# live

live:
environment Terraform roots

purpose:
separate state per env directory

runtime:
dev/stage/prod never share state key

dependency:
backend.tf per env

future:
workspace automation

failure:
state overwrite across envs
