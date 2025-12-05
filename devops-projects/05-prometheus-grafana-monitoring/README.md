# Prometheus & Grafana Monitoring Stack

## Overview
Complete monitoring solution with Prometheus for metrics collection, Grafana for visualization, and Alertmanager for notifications.

## What This Project Does
Think of this as a health monitoring system for your applications and servers. Prometheus collects data about how your systems are performing, and Grafana turns that data into beautiful, easy-to-understand dashboards.

## Components
- **Prometheus**: Collects and stores metrics
- **Grafana**: Creates beautiful dashboards
- **Alertmanager**: Sends alerts when things go wrong
- **Node Exporter**: Collects server metrics (CPU, memory, disk)
- **cAdvisor**: Monitors Docker containers
- **Blackbox Exporter**: Checks if websites are up

## Prerequisites
- Docker and Docker Compose

## Project Structure
```
├── docker-compose.yml
├── prometheus/
│   ├── prometheus.yml      # Prometheus configuration
│   └── alerts.yml         # Alert rules
├── grafana/
│   ├── dashboards/        # Pre-configured dashboards
│   └── datasources.yml    # Auto-configure Prometheus
├── alertmanager/
│   └── config.yml        # Alert routing
└── exporters/
    └── blackbox.yml
```

## Quick Start

### 1. Start the monitoring stack
```bash
cd /workspace/devops-projects/05-prometheus-grafana-monitoring
docker-compose up -d
```

### 2. Access the services
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090
- **Alertmanager**: http://localhost:9093

### 3. View pre-built dashboards
In Grafana, go to Dashboards and you'll find:
- System Metrics Dashboard
- Docker Container Monitoring
- Application Performance Monitoring

## What You'll Monitor

### System Metrics
- CPU usage
- Memory usage
- Disk space
- Network traffic
- System uptime

### Container Metrics
- Container CPU and memory
- Container restart counts
- Container network I/O
- Running/stopped containers

### Application Metrics
- HTTP request rates
- Response times
- Error rates
- Custom business metrics

## Key Concepts

### Prometheus
- **Scraping**: Prometheus pulls metrics from targets every 15 seconds
- **Time Series**: Metrics are stored with timestamps
- **PromQL**: Query language to analyze metrics
- **Labels**: Tag metrics for filtering

### Grafana
- **Dashboards**: Visual representation of metrics
- **Panels**: Individual charts/graphs
- **Variables**: Make dashboards dynamic
- **Annotations**: Mark important events

### Alerting
- **Rules**: Define when to trigger alerts
- **Routes**: Decide where to send alerts
- **Inhibition**: Prevent alert spam
- **Silences**: Temporarily disable alerts

## Example Queries (PromQL)

### CPU Usage
```promql
100 - (avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

### Memory Usage
```promql
(node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100
```

### HTTP Request Rate
```promql
rate(http_requests_total[5m])
```

## Setting Up Alerts

Alerts are defined in `prometheus/alerts.yml`:
- High CPU usage (> 80%)
- Low disk space (< 10%)
- Service down
- High error rate

Notifications can be sent to:
- Email
- Slack
- PagerDuty
- Webhook

## Adding Custom Metrics

For your application, add Prometheus client library:

**Node.js:**
```javascript
const promClient = require('prom-client');
const counter = new promClient.Counter({
  name: 'api_requests_total',
  help: 'Total API requests'
});
counter.inc();
```

**Python:**
```python
from prometheus_client import Counter
requests_counter = Counter('api_requests_total', 'Total API requests')
requests_counter.inc()
```

## Best Practices
- Use meaningful metric names
- Add labels for filtering
- Set appropriate scrape intervals
- Create actionable alerts (not noise)
- Document your dashboards

## Troubleshooting
- Check if targets are up: Prometheus > Status > Targets
- Verify metrics: Prometheus > Graph tab
- Test queries before creating dashboards
- Check Alertmanager logs: `docker logs alertmanager`

## Stop Monitoring Stack
```bash
docker-compose down
```

## Keep Data When Restarting
Data persists in Docker volumes, so you won't lose historical metrics when restarting.
