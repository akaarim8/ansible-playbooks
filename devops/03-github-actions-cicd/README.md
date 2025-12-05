# 🔄 Project 03: GitHub Actions CI/CD

## What is CI/CD?

**CI (Continuous Integration):** Automatically test your code every time you push changes.

**CD (Continuous Deployment):** Automatically deploy your code after tests pass.

**In simple terms:** Your code is automatically tested and deployed whenever you make changes. No manual work needed!

---

## 🎯 What You'll Build

A GitHub Actions workflow that:
1. ✅ Runs tests when you push code
2. ✅ Builds a Docker image
3. ✅ Pushes image to Docker Hub (optional)

---

## 📁 Project Files

```
03-github-actions-cicd/
├── .github/
│   └── workflows/
│       ├── ci.yml          # Test workflow
│       └── build-deploy.yml # Build & deploy workflow
├── app.py                  # Sample app
├── test_app.py            # Tests for the app
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## 🚀 Step-by-Step Guide

### Step 1: Understand the Workflow File

GitHub Actions workflows live in `.github/workflows/`. Here's what our CI workflow does:

```yaml
name: CI Pipeline

on:
  push:           # Run when code is pushed
  pull_request:   # Run on pull requests

jobs:
  test:           # Job name
    runs-on: ubuntu-latest   # Use Ubuntu runner
    steps:
      - uses: actions/checkout@v4     # Get code
      - name: Setup Python
        uses: actions/setup-python@v4
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: pytest
```

### Step 2: Add to Your Repository

1. Copy the `.github/workflows/` folder to your repo root
2. Push to GitHub
3. Go to the "Actions" tab to see it run!

### Step 3: Watch the Magic

Every time you push code:
1. GitHub spins up a fresh Ubuntu server
2. Checks out your code
3. Installs dependencies
4. Runs your tests
5. Shows you ✅ or ❌

---

## 🔧 Workflow Triggers

```yaml
on:
  # Run on pushes to main branch
  push:
    branches: [main]
  
  # Run on pull requests
  pull_request:
    branches: [main]
  
  # Run on a schedule (cron)
  schedule:
    - cron: '0 0 * * *'  # Every day at midnight
  
  # Run manually from GitHub UI
  workflow_dispatch:
```

---

## 📊 Workflow Status Badge

Add this to your README to show build status:

```markdown
![CI](https://github.com/YOUR_USERNAME/YOUR_REPO/workflows/CI%20Pipeline/badge.svg)
```

---

## ✅ Success Checklist

- [ ] Workflow file is in `.github/workflows/`
- [ ] Pushed to GitHub
- [ ] Action runs on the "Actions" tab
- [ ] Tests pass (green checkmark)

---

## 🎓 What You Learned

1. **Workflow files** - YAML files that define automation
2. **Triggers (on:)** - When workflows run
3. **Jobs** - Groups of steps that run on a fresh server
4. **Steps** - Individual commands or actions
5. **Actions** - Reusable automation packages

---

## 🔜 Next Steps

Move on to **Project 04: Terraform Basics** to learn infrastructure as code!
