# Workload trust boundaries

The namespace enforces restricted Pod Security Standards. The service runs as non-root with a read-only root filesystem, dropped capabilities, runtime-default seccomp and no service account token. It needs no Kubernetes API privileges, so no RoleBinding is created.

NetworkPolicy permits TCP 8080 from same-namespace pods labelled access=demo-client and denies workload egress. Labels are not cryptographic identity; restrict who may create or label pods. Enforcement requires a compatible CNI. Default kind networking must not be assumed to enforce policy. Port-forward tests do not prove network isolation.

The image uses a mutable base tag for simplicity. Production should pin a reviewed digest, scan dependencies and image layers, generate an SBOM, sign the image and enforce admission policy. No secrets are required.
