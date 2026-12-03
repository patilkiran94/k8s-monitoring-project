# Kubernetes Monitoring Project

A Kubernetes monitoring setup containing application manifests, Helm charts, and cluster configurations.

## Repository Structure

```text
├── app/    # Application source code and Docker configurations
├── helm/   # Helm charts and custom values files
└── k8s/    # Raw Kubernetes manifests (Deployments, Services, ConfigMaps, etc.)
```

## Quick Start

### Deploy with Kubernetes Manifests
```bash
kubectl apply -f k8s/
```

### Deploy with Helm
```bash
helm upgrade --install k8s-monitoring ./helm
```
