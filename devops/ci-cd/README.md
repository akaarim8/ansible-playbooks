# CI/CD Pipeline

Continuous Integration (CI) and Continuous Deployment (CD) automate testing and deployment.

## What is CI/CD?

- **CI (Continuous Integration)**: Automatically test code when you push changes
- **CD (Continuous Deployment)**: Automatically deploy code when tests pass

## How It Works

1. You push code to GitHub
2. GitHub Actions automatically:
   - Runs tests
   - Builds Docker image
   - Deploys if everything passes

## Setup

1. Create a GitHub repository
2. Copy `.github/workflows/ci.yml` to your repo
3. Push code - pipeline runs automatically!

## Customization

Edit `.github/workflows/ci.yml` to:
- Add more test steps
- Deploy to different environments
- Add security scans
- Send notifications
