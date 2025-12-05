# DevOps Project

A beginner-friendly DevOps project demonstrating CI/CD pipelines, containerization, and infrastructure automation.

## What is DevOps?

DevOps combines software development (Dev) and IT operations (Ops) to shorten the development lifecycle and deliver high-quality software continuously.

## Project Structure

```
devops/
├── ci-cd/              # Continuous Integration/Continuous Deployment
├── docker/             # Containerization examples
├── infrastructure/     # Infrastructure as Code (IaC)
├── monitoring/         # Monitoring and logging
└── scripts/           # Automation scripts
```

## Getting Started

### Prerequisites
- Docker installed
- Git installed
- Basic terminal knowledge

### Quick Start

1. **Build a Docker container:**
   ```bash
   cd docker
   docker build -t my-app .
   docker run -p 3000:3000 my-app
   ```

2. **Run CI/CD pipeline:**
   ```bash
   cd ci-cd
   # Follow instructions in ci-cd/README.md
   ```

## Learning Path

1. Start with `docker/` - Learn containerization basics
2. Move to `ci-cd/` - Understand automated pipelines
3. Explore `infrastructure/` - Learn Infrastructure as Code
4. Check `monitoring/` - See how to monitor applications
