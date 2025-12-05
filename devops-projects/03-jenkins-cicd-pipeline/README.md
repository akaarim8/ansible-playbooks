# Jenkins CI/CD Pipeline

## Overview
Complete CI/CD pipeline using Jenkins with Docker, automated testing, security scanning, and deployment to Kubernetes.

## What This Project Does
Jenkins is like a robot assistant that automatically tests and deploys your code every time you make changes. Instead of manually testing and deploying, Jenkins does it all for you!

## Pipeline Features
- **Source Control**: Automated Git checkout
- **Build**: Maven/Gradle/npm build process
- **Unit Tests**: Run automated tests
- **Code Quality**: SonarQube analysis
- **Security Scan**: OWASP dependency check
- **Docker Build**: Create container images
- **Registry Push**: Push to Docker Hub/ECR
- **Deploy**: Automated deployment to Kubernetes
- **Notifications**: Slack/Email alerts

## Prerequisites
- Docker and Docker Compose
- kubectl configured
- GitHub/GitLab account

## Project Structure
```
├── docker-compose.yml          # Jenkins and supporting services
├── jenkins/
│   ├── Dockerfile
│   ├── plugins.txt            # Pre-installed plugins
│   └── casc.yaml             # Configuration as Code
├── pipelines/
│   ├── Jenkinsfile.nodejs    # Node.js pipeline
│   ├── Jenkinsfile.python    # Python pipeline
│   ├── Jenkinsfile.java      # Java pipeline
│   └── Jenkinsfile.multi     # Multi-branch pipeline
└── scripts/
    ├── build.sh
    ├── test.sh
    └── deploy.sh
```

## Quick Start

### 1. Start Jenkins
```bash
cd /workspace/devops-projects/03-jenkins-cicd-pipeline
docker-compose up -d
```

### 2. Get the initial admin password
```bash
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

### 3. Access Jenkins
Open browser to: http://localhost:8080

### 4. Create your first pipeline
- Click "New Item"
- Choose "Pipeline"
- Use one of the Jenkinsfiles from the pipelines/ directory

## Key Concepts You'll Learn
- **Continuous Integration (CI)**: Automatically test code changes
- **Continuous Delivery (CD)**: Automatically deploy tested code
- **Pipeline as Code**: Define pipelines in version control
- **Stage Gates**: Manual approval steps
- **Parallel Execution**: Run multiple tasks at once
- **Build Artifacts**: Save build outputs
- **Environment Variables**: Configure different environments

## Pipeline Stages Explained

1. **Checkout**: Get the latest code from Git
2. **Build**: Compile/bundle your application
3. **Test**: Run automated tests
4. **Quality Gate**: Check code quality standards
5. **Security Scan**: Find vulnerabilities
6. **Package**: Create deployable artifact
7. **Deploy Dev**: Deploy to development environment
8. **Deploy Staging**: Deploy to staging (after approval)
9. **Deploy Production**: Deploy to production (after approval)

## Included Services
- **Jenkins**: CI/CD server (port 8080)
- **SonarQube**: Code quality (port 9000)
- **Nexus**: Artifact repository (port 8081)
- **Docker Registry**: Private registry (port 5000)

## Best Practices Implemented
- Declarative pipeline syntax
- Shared libraries for reusable code
- Credentials management with Jenkins secrets
- Multi-branch pipelines for feature branches
- Blue Ocean UI for better visualization
- Pipeline caching for faster builds

## Troubleshooting
- Check Jenkins logs: `docker logs jenkins`
- Restart Jenkins: `docker-compose restart jenkins`
- Clean workspace: Jenkins UI > Manage Jenkins > Clean up

## Stop Services
```bash
docker-compose down
```
