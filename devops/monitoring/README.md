# Monitoring and Logging

Monitor your applications to know if they're working correctly.

## Why Monitor?

- Know if your app is down
- See performance issues
- Track errors
- Understand user behavior

## Tools

### Prometheus
- Collects metrics (numbers)
- Example: CPU usage, request count, response time

### Grafana
- Visualizes metrics in dashboards
- Makes graphs and charts

### ELK Stack (Elasticsearch, Logstash, Kibana)
- Collects and searches logs
- Helps find errors

## Quick Start

1. **Start Prometheus:**
   ```bash
   docker run -p 9090:9090 -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml prom/prometheus
   ```

2. **View metrics:**
   Open http://localhost:9090 in your browser

## What to Monitor

- **Application health**: Is it running?
- **Performance**: How fast is it?
- **Errors**: What's failing?
- **Resources**: CPU, memory, disk usage
