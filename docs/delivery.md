# Delivery and promotion

CI runs unit tests, builds the image, renders overlays and deploys dev to a disposable kind cluster. The local image is loaded directly rather than pushed to a registry. Smoke tests check rollout and HTTP response through port-forward.

For real delivery, build once, publish to an approved registry, scan and sign the immutable digest, and promote that digest through reviewed overlay changes. Use environment approvals and short-lived identity federation for registry and cluster access. GitOps reconciliation is a candidate for production, not installed here.

Rollback by reverting the reviewed image digest and configuration, or use rollout undo for an emergency followed by reconciliation of Git. Database migrations require independent compatibility and recovery plans; this service has no persistent data.
