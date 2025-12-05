# ☸️ Project 05: Kubernetes Introduction

## What is Kubernetes (K8s)?

**In simple terms:** Kubernetes is like a manager for your containers. It automatically runs, scales, and heals your containerized apps.

**Problem it solves:**
- What if a container crashes? (K8s restarts it automatically)
- What if you need more copies? (K8s scales up/down)
- How do containers find each other? (K8s handles networking)
- How to deploy updates without downtime? (K8s does rolling updates)

---

## 🎯 What You'll Build

A simple web app deployed on Kubernetes with:
1. A Deployment (runs your containers)
2. A Service (network access to containers)
3. Auto-scaling capabilities

---

## 📁 Project Files

```
05-kubernetes-intro/
├── deployment.yaml     # How to run the app
├── service.yaml        # How to access the app
├── configmap.yaml      # Configuration
└── README.md
```

---

## 🚀 Getting Started

### Option 1: Use Minikube (Local Kubernetes)

```bash
# Install Minikube (local Kubernetes cluster)
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube

# Start Minikube
minikube start

# Verify it's running
kubectl get nodes
```

### Option 2: Use Docker Desktop

Docker Desktop includes Kubernetes. Enable it in Settings > Kubernetes.

---

## 📝 Step-by-Step Guide

### Step 1: Understand Kubernetes Objects

```
┌─────────────────────────────────────────────────┐
│                    Cluster                       │
│  ┌─────────────────────────────────────────┐    │
│  │              Namespace                   │    │
│  │  ┌────────────┐    ┌────────────┐       │    │
│  │  │ Deployment │    │  Service   │       │    │
│  │  │            │    │            │       │    │
│  │  │ ┌──────┐   │    │  Port 80   │       │    │
│  │  │ │ Pod  │   │◄───│            │       │    │
│  │  │ └──────┘   │    └────────────┘       │    │
│  │  │ ┌──────┐   │                         │    │
│  │  │ │ Pod  │   │                         │    │
│  │  │ └──────┘   │                         │    │
│  │  └────────────┘                         │    │
│  └─────────────────────────────────────────┘    │
└─────────────────────────────────────────────────┘
```

- **Pod:** Smallest unit - contains one or more containers
- **Deployment:** Manages pods - ensures correct number running
- **Service:** Network endpoint - routes traffic to pods

### Step 2: Apply the Configuration

```bash
# Create everything
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f configmap.yaml

# Or apply all at once
kubectl apply -f .
```

### Step 3: Check Status

```bash
# See all resources
kubectl get all

# See pods
kubectl get pods

# See services
kubectl get services

# See detailed info about a pod
kubectl describe pod <pod-name>
```

### Step 4: Access Your App

```bash
# For Minikube, get the URL
minikube service my-app --url

# For other setups, use port-forward
kubectl port-forward service/my-app 8080:80
# Then visit http://localhost:8080
```

### Step 5: Scale Up

```bash
# Scale to 5 replicas
kubectl scale deployment my-app --replicas=5

# Watch pods spin up
kubectl get pods -w
```

### Step 6: Clean Up

```bash
# Delete everything
kubectl delete -f .
```

---

## 🔧 Essential kubectl Commands

```bash
# Get resources
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get all

# Describe (detailed info)
kubectl describe pod <name>

# Logs
kubectl logs <pod-name>

# Shell into a pod
kubectl exec -it <pod-name> -- /bin/sh

# Scale deployment
kubectl scale deployment <name> --replicas=N

# Apply changes
kubectl apply -f <file.yaml>

# Delete resources
kubectl delete -f <file.yaml>
```

---

## ✅ Success Checklist

- [ ] Kubernetes cluster is running (minikube/docker desktop)
- [ ] kubectl is installed and configured
- [ ] Deployment is created and pods are running
- [ ] Service is created and app is accessible
- [ ] Can scale the deployment up and down

---

## 🎓 What You Learned

1. **Pods** - Containers running in Kubernetes
2. **Deployments** - Manage pod replicas and updates
3. **Services** - Network access to pods
4. **kubectl** - Command-line tool for Kubernetes
5. **Scaling** - Easily adjust number of replicas

---

## 🔜 Next Steps

Congratulations! You've completed the DevOps basics!

Continue to **DevSecOps** to learn about security automation!
