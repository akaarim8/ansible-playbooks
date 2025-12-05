# Kubernetes Microservices Deployment

## Overview
A complete microservices application deployed on Kubernetes with service mesh, autoscaling, and monitoring.

## What This Project Does
This project shows you how to deploy multiple small applications (microservices) that work together on Kubernetes, which is like a smart system that manages containers (isolated environments for your apps).

## Architecture
- **Frontend Service**: React application
- **Backend API**: Node.js REST API
- **Database**: PostgreSQL
- **Cache**: Redis
- **Service Mesh**: Istio for traffic management
- **Monitoring**: Prometheus & Grafana

## Prerequisites
- Kubernetes cluster (minikube, kind, or cloud provider)
- kubectl installed
- Docker installed

## Project Structure
```
├── k8s/
│   ├── namespace.yaml
│   ├── frontend/
│   ├── backend/
│   ├── database/
│   ├── redis/
│   └── ingress.yaml
├── apps/
│   ├── frontend/
│   └── backend/
└── monitoring/
```

## Quick Start

### 1. Create the namespace
```bash
kubectl apply -f k8s/namespace.yaml
```

### 2. Deploy the database
```bash
kubectl apply -f k8s/database/
```

### 3. Deploy Redis cache
```bash
kubectl apply -f k8s/redis/
```

### 4. Deploy backend API
```bash
kubectl apply -f k8s/backend/
```

### 5. Deploy frontend
```bash
kubectl apply -f k8s/frontend/
```

### 6. Apply ingress rules
```bash
kubectl apply -f k8s/ingress.yaml
```

## Key Concepts You'll Learn
- **Deployments**: How to run and manage your applications
- **Services**: How applications talk to each other
- **ConfigMaps & Secrets**: How to manage configuration and passwords
- **Horizontal Pod Autoscaling**: Automatically scale based on traffic
- **Rolling Updates**: Update apps without downtime
- **Health Checks**: Make sure your apps are running correctly

## Monitoring
Access Grafana dashboard:
```bash
kubectl port-forward -n monitoring svc/grafana 3000:3000
```

## Testing Autoscaling
Generate load to test autoscaling:
```bash
kubectl run -i --tty load-generator --rm --image=busybox --restart=Never -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://backend-service; done"
```

## Clean Up
```bash
kubectl delete namespace microservices-demo
```
