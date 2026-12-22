# Architecture and trade-offs

The service is stateless: requests can reach any ready replica, and process-local counters reset on restart. ClusterIP provides internal discovery without public exposure. External access requires an ingress or Gateway API controller, TLS and authentication.

Requests reserve scheduling capacity; limits constrain consumption. CPU HPA uses utilisation relative to requests, not limits. At 100m request and 70% target, the nominal target is 70m per pod. The quota accommodates six replicas and one surge at configured limits. HPA requires the resource metrics API. The production overlay removes the fixed replica count to avoid resetting autoscaler decisions on reapply.

Two replicas do not guarantee availability across nodes or zones. Production requires topology spread, spare capacity and failure-domain design. PDB protects against eligible voluntary evictions, not node failure. Health probes test process responsiveness, not downstream health.

For AKS/EKS evaluate workload identity, registry authentication, CNI policy support, node lifecycle, private API access and managed control-plane responsibilities.
