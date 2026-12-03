# Kubernetes Monitoring Project

An end-to-end Kubernetes monitoring and alerting stack built with **Prometheus**, **Grafana**, and **Alertmanager**, alongside custom application instrumentation.

## Architecture & Components

* **Prometheus**: Scrapes metrics from Kubernetes nodes, pods, and the custom application (`app/`).
* **Grafana**: Visualizes cluster health, resource utilization, and application metrics via dashboards.
* **Alertmanager**: Handles alert routing, deduplication, and notifications triggered by Prometheus alerting rules.

## Repository Structure

```text
├── app/    # Instrumented application source code & Dockerfile
├── helm/   # Helm charts and custom values (Prometheus, Grafana, Alertmanager)
└── k8s/    # Kubernetes manifests (Deployments, Services, ServiceMonitors, AlertRules)
```

## Quick Start

### 1. Deploy Monitoring Stack via Helm
```bash
helm upgrade --install monitoring ./helm -n monitoring --create-namespace
```

### 2. Apply Custom Kubernetes Manifests & Alert Rules
```bash
kubectl apply -f k8s/ -n monitoring
```

## Accessing the Dashboards

Use port-forwarding to access the web interfaces locally:

* **Grafana**:
  ```bash
  kubectl port-forward svc/grafana 3000:80 -n monitoring
  ```
  *(Open `http://localhost:3000`)*

* **Prometheus**:
  ```bash
  kubectl port-forward svc/prometheus-server 9090:80 -n monitoring
  ```
  *(Open `http://localhost:9090`)*

* **Alertmanager**:
  ```bash
  kubectl port-forward svc/alertmanager 9093:9093 -n monitoring
  ```
  *(Open `http://localhost:9093`)*
