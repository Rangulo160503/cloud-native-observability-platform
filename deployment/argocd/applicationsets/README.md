# applicationsets

applicationsets:
multi-cluster fan-out generators

purpose:
matrix/list/cluster generators → Applications

runtime:
one Helm release per service×cluster

dependency:
cluster secrets labeled platform.runtime/*

future:
progressive delivery hooks

failure:
zero Applications when labels mismatch
