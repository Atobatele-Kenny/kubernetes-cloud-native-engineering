# Operational runbook

Start with rollout status, pod events, logs and service endpoints. Use kubectl -n cloud-demo get pods,svc,endpointslices and kubectl -n cloud-demo describe deployment demo. Pending pods suggest quota, scheduling or image issues; repeated restarts require logs --previous and probe investigation. A ready pod with unreachable service requires selector, target port, CNI and policy checks.

Metrics are exposed at /metrics in Prometheus text format. The counter measures root requests per process, not errors or latency. A monitoring stack must scrape permitted targets and aggregate counter rates across replicas. Establish availability and latency SLOs using external measurements; no alerting stack is installed.

For rollout failure inspect events and image availability, then revert the change. For voluntary disruption inspect the PDB and spare capacity before draining. For scaling problems inspect HPA conditions and the resource metrics API. Establish actual saturation and quota headroom before changing limits.
