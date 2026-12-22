# Disposable local lab

Requires Docker, kind and kubectl. Never run against an existing production context.

```bash
docker build -t cloud-native-demo:local .
kind create cluster --name cloud-demo
kind load docker-image cloud-native-demo:local --name cloud-demo
kubectl --context kind-cloud-demo apply -k k8s/overlays/dev
kubectl --context kind-cloud-demo -n cloud-demo rollout status deployment/demo --timeout=120s
kubectl --context kind-cloud-demo -n cloud-demo port-forward svc/demo 8080:80
```

From another terminal: curl http://localhost:8080/ and curl http://localhost:8080/metrics. Stop port-forward before cleanup: kind delete cluster --name cloud-demo. The production overlay is rendered only unless metrics-server and a suitable CNI are installed.
