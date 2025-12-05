# 🚀 Getting Started Guide

Welcome! This guide will help you get up and running with your first project in 15 minutes.

## Choose Your Path

### Path 1: Complete Beginner (Never used Docker/Kubernetes)
**Start here:** Prometheus & Grafana Monitoring

**Why?** 
- Simple Docker Compose setup
- Immediate visual feedback with dashboards
- Learn monitoring basics
- No coding required to start

**Steps:**
```bash
cd devops-projects/05-prometheus-grafana-monitoring
docker-compose up -d
# Open http://localhost:3000 (Grafana)
# Login: admin/admin
```

---

### Path 2: Beginner Developer (Know Python/JavaScript)
**Start here:** LangChain RAG System

**Why?**
- Exciting AI application
- See results immediately
- Learn modern AI techniques
- Useful for real projects

**Steps:**
```bash
# 1. Get OpenAI API key from https://platform.openai.com
export OPENAI_API_KEY="your-key-here"

# 2. Install dependencies
cd agentic-ai-projects/01-langchain-rag-system
pip install -r requirements.txt

# 3. Run example
python examples/simple_rag.py
```

---

### Path 3: Have DevOps Experience
**Start here:** Kubernetes Microservices

**Why?**
- Production-ready patterns
- Learn K8s best practices
- Microservices architecture
- Service mesh experience

**Steps:**
```bash
cd devops-projects/01-kubernetes-microservices
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/
```

---

### Path 4: ML Engineer
**Start here:** MLflow Experiment Tracking

**Why?**
- Essential for ML in production
- Track and compare experiments
- Model versioning
- Easy deployment

**Steps:**
```bash
cd mlops-projects/01-mlflow-experiment-tracking
docker-compose up -d
# Open http://localhost:5000
python examples/sklearn_example.py
```

---

### Path 5: Security Focused
**Start here:** Security Scanning Pipeline

**Why?**
- Learn security tools
- Integrate into CI/CD
- Find vulnerabilities
- Compliance requirements

**Steps:**
```bash
cd devsecops-projects/01-security-scanning-pipeline
./scripts/run-all-scans.sh
# Check ./reports/ folder
```

---

## Essential Setup

### 1. Install Docker

**Mac:**
```bash
brew install --cask docker
```

**Windows:**
Download Docker Desktop from docker.com

**Linux:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
```

### 2. Install Docker Compose

Usually comes with Docker Desktop. Verify:
```bash
docker-compose --version
```

### 3. For Kubernetes Projects

**Mac/Windows:**
- Enable Kubernetes in Docker Desktop

**Linux:**
```bash
# Install minikube
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube

# Start cluster
minikube start
```

### 4. For AI Projects

```bash
# Install Python 3.9+
python --version

# Install common dependencies
pip install openai langchain langchain-community
```

---

## First Project Walkthrough

Let's complete your first project together!

### Project: Prometheus Monitoring (15 minutes)

#### Step 1: Navigate to project
```bash
cd devops-projects/05-prometheus-grafana-monitoring
```

#### Step 2: Review files
```bash
ls -la
# You'll see:
# - docker-compose.yml (defines all services)
# - prometheus/ (Prometheus config)
# - grafana/ (Grafana dashboards)
# - README.md (detailed documentation)
```

#### Step 3: Start services
```bash
docker-compose up -d
```

This starts:
- Prometheus (metrics collection)
- Grafana (visualization)
- Node Exporter (system metrics)
- Alertmanager (alerts)

#### Step 4: Access services

**Grafana Dashboard:**
1. Open: http://localhost:3000
2. Login: admin / admin
3. Skip password change for now
4. Click "Dashboards" → Browse
5. You'll see system metrics!

**Prometheus:**
1. Open: http://localhost:9090
2. Click "Status" → "Targets"
3. All should be "UP"

#### Step 5: Query metrics

In Prometheus:
```
# CPU usage
100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

# Memory usage
node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes * 100
```

#### Step 6: Create alert

Edit `prometheus/alerts.yml` and add:
```yaml
- alert: HighCPU
  expr: cpu_usage > 80
  for: 5m
  annotations:
    summary: "High CPU detected!"
```

#### Step 7: Stop services
```bash
docker-compose down
```

**Congratulations! 🎉** You've completed your first project!

---

## Common Commands

### Docker
```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Remove everything
docker-compose down -v
```

### Kubernetes
```bash
# Apply configuration
kubectl apply -f file.yaml

# Get resources
kubectl get pods
kubectl get services

# View logs
kubectl logs pod-name

# Delete resources
kubectl delete -f file.yaml
```

### General
```bash
# Check if service is running
curl http://localhost:8000/health

# View file contents
cat README.md

# Find files
find . -name "*.yaml"
```

---

## Troubleshooting

### "Port already in use"
```bash
# Find process using port
sudo lsof -i :8000

# Kill it
kill -9 <PID>
```

### "Docker daemon not running"
```bash
# Mac/Windows: Start Docker Desktop
# Linux:
sudo systemctl start docker
```

### "Permission denied"
```bash
# Add yourself to docker group
sudo usermod -aG docker $USER
# Then logout and login again
```

### "Cannot connect to API"
```bash
# Check if service is running
docker ps

# Check service logs
docker logs container-name
```

### "Out of disk space"
```bash
# Clean up Docker
docker system prune -a

# Remove unused volumes
docker volume prune
```

---

## Next Steps

After completing your first project:

1. **Read the README** thoroughly
2. **Modify something** - change a configuration
3. **Break something** - learn from errors
4. **Fix it** - understand how it works
5. **Try another project**

---

## Learning Tips

### 1. Don't Skip the Basics
- Read each README completely
- Understand what each service does
- Draw diagrams if helpful

### 2. Learn by Doing
- Type commands yourself (don't just copy-paste)
- Break things intentionally
- Experiment with configurations

### 3. Document Your Journey
- Keep notes of issues you face
- Write down solutions
- Share your learnings

### 4. Build Your Own
- Start with examples
- Modify for your use case
- Create new features

### 5. Join Communities
- GitHub Discussions
- Discord servers
- Reddit (r/devops, r/kubernetes)
- Stack Overflow

---

## Suggested Learning Order

### Week 1: Foundation
- Day 1-2: Prometheus & Grafana Monitoring
- Day 3-4: Docker Compose Stack
- Day 5-7: Jenkins CI/CD Pipeline

### Week 2: Security
- Day 1-3: Security Scanning Pipeline
- Day 4-7: Secrets Management

### Week 3: Cloud Infrastructure
- Day 1-4: Terraform AWS
- Day 5-7: Kubernetes Microservices

### Week 4: Machine Learning
- Day 1-3: MLflow Tracking
- Day 4-7: Model Deployment

### Week 5: AI Agents
- Day 1-3: RAG System
- Day 4-5: Multi-Agent System
- Day 6-7: Research Agent

---

## Resources

### Video Tutorials
- Search YouTube for: "Docker tutorial", "Kubernetes basics", "LangChain tutorial"
- Watch at 1.5x speed
- Take notes

### Documentation
- Official docs are your best friend
- Use Ctrl+F to search
- Bookmark frequently used pages

### Practice
- https://labs.play-with-docker.com (Free Docker playground)
- https://www.katacoda.com (Interactive scenarios)
- https://killercoda.com (Kubernetes scenarios)

### Communities
- DevOps Discord servers
- r/devops subreddit
- Kubernetes Slack
- LangChain Discord

---

## FAQ

**Q: How much does this cost?**
A: Most projects are free to run locally. Cloud deployments vary but can be done on free tiers.

**Q: How long will it take to complete all projects?**
A: 3-6 months part-time, 1-2 months full-time.

**Q: Do I need a powerful computer?**
A: 8GB RAM minimum, 16GB recommended. Most projects work fine on modern laptops.

**Q: Can I use Windows?**
A: Yes! Use Docker Desktop or WSL2 for Linux environment.

**Q: What if I get stuck?**
A: 1) Check the project's README troubleshooting section, 2) Search the error message, 3) Ask in GitHub Issues.

**Q: Are these production-ready?**
A: They follow production best practices but need customization for your specific use case.

---

## Your First Day Checklist

- [ ] Install Docker
- [ ] Clone this repository  
- [ ] Choose your learning path
- [ ] Complete one project
- [ ] Star this repository ⭐
- [ ] Share your progress
- [ ] Plan tomorrow's project

---

**Remember:** Everyone starts somewhere. Don't worry about understanding everything immediately. Focus on making progress, one project at a time.

**Need help?** Open an issue on GitHub. We're here to help!

**Good luck on your journey! 🚀**
