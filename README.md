# Kubernetes & Cloud-Native Engineering

I use a small stateless HTTP service to explore the engineering decisions behind delivering and operating a containerised workload. The application is deliberately simple: the focus is orchestration, isolation, availability and operational behaviour.

```mermaid
flowchart LR
 Client --> Service[ClusterIP]
 Service --> A[Pod replica]
 Service --> B[Pod replica]
 A --> Metrics[HTTP metrics]
 B --> Metrics
 HPA[CPU autoscaler] --> Deployment
 Deployment --> A
 Deployment --> B
```

Kustomize overlays model development and production-like environments. They use the same namespace and must target separate clusters. See [architecture](docs/architecture.md), [security](docs/security.md), [delivery](docs/delivery.md) and [operations](docs/operations.md).

## Validation
```bash
python3 -m unittest discover -s tests -v
kubectl kustomize k8s/overlays/dev
kubectl kustomize k8s/overlays/prod
```
CI builds the image and tests the development deployment in a disposable kind cluster. See [local lab](docs/lab.md). No paid cloud cluster is required. AKS and EKS are potential targets, not validated deployments. Network policy requires compatible CNI; autoscaling requires metrics-server. No external ingress, persistent data or monitoring stack is installed. The image tag is local, not a published registry artifact.
