#!/bin/bash

# Security Scanning Pipeline - Run All Scans
# This script runs all security scanning tools sequentially

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Security Scanning Pipeline${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""

# Create reports directory
mkdir -p reports

# Function to print section headers
print_header() {
    echo ""
    echo -e "${YELLOW}========================================${NC}"
    echo -e "${YELLOW}$1${NC}"
    echo -e "${YELLOW}========================================${NC}"
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# 1. Secret Scanning
print_header "1. Scanning for Secrets and Credentials"
if command_exists gitleaks; then
    gitleaks detect --source . --report-path reports/gitleaks.json --report-format json --verbose
    echo -e "${GREEN}✓ Secret scanning completed${NC}"
else
    echo -e "${RED}⚠ GitLeaks not installed. Skipping...${NC}"
    echo "Install: brew install gitleaks OR docker pull zricethezav/gitleaks"
fi

# 2. Dependency Scanning
print_header "2. Scanning Dependencies for Vulnerabilities"
if [ -f "package.json" ]; then
    echo "Scanning Node.js dependencies..."
    npm audit --json > reports/npm-audit.json || true
    echo -e "${GREEN}✓ npm audit completed${NC}"
fi

if [ -f "requirements.txt" ]; then
    echo "Scanning Python dependencies..."
    if command_exists safety; then
        safety check --json > reports/safety.json || true
        echo -e "${GREEN}✓ Python safety check completed${NC}"
    else
        echo -e "${RED}⚠ Safety not installed. Run: pip install safety${NC}"
    fi
fi

# Run Trivy for comprehensive dependency scanning
if command_exists trivy; then
    trivy fs --format json --output reports/trivy-fs.json .
    echo -e "${GREEN}✓ Trivy filesystem scan completed${NC}"
else
    echo -e "${RED}⚠ Trivy not installed${NC}"
fi

# 3. Static Application Security Testing (SAST)
print_header "3. Static Application Security Testing"
if command_exists semgrep; then
    semgrep --config=auto --json --output=reports/semgrep.json .
    echo -e "${GREEN}✓ Semgrep SAST completed${NC}"
else
    echo -e "${RED}⚠ Semgrep not installed. Run: pip install semgrep${NC}"
fi

# Language-specific SAST
if [ -f "package.json" ]; then
    if command_exists eslint; then
        eslint . --format json --output-file reports/eslint.json || true
        echo -e "${GREEN}✓ ESLint completed${NC}"
    fi
fi

if [ -f "requirements.txt" ] || [ -f "setup.py" ]; then
    if command_exists bandit; then
        bandit -r . -f json -o reports/bandit.json || true
        echo -e "${GREEN}✓ Bandit Python security scan completed${NC}"
    else
        echo -e "${RED}⚠ Bandit not installed. Run: pip install bandit${NC}"
    fi
fi

# 4. Container Scanning
print_header "4. Container Image Scanning"
if [ -f "Dockerfile" ]; then
    if command_exists docker; then
        # Build image for scanning
        docker build -t security-scan-test:latest . || true
        
        if command_exists trivy; then
            trivy image --format json --output reports/trivy-image.json security-scan-test:latest
            echo -e "${GREEN}✓ Container image scan completed${NC}"
        fi
        
        if command_exists dockle; then
            dockle --format json --output reports/dockle.json security-scan-test:latest || true
            echo -e "${GREEN}✓ Dockle image linting completed${NC}"
        fi
    fi
else
    echo "No Dockerfile found. Skipping container scanning."
fi

# 5. Infrastructure as Code Scanning
print_header "5. Infrastructure as Code Security"
if [ -d "terraform" ] || [ -f "*.tf" ]; then
    if command_exists checkov; then
        checkov -d . --output json --output-file-path reports > reports/checkov.json || true
        echo -e "${GREEN}✓ Checkov IaC scan completed${NC}"
    else
        echo -e "${RED}⚠ Checkov not installed. Run: pip install checkov${NC}"
    fi
    
    if command_exists tfsec; then
        tfsec . --format json > reports/tfsec.json || true
        echo -e "${GREEN}✓ tfsec scan completed${NC}"
    fi
fi

if [ -d "k8s" ] || [ -f "*.yaml" ]; then
    if command_exists kubesec; then
        find . -name "*.yaml" -o -name "*.yml" | while read file; do
            kubesec scan "$file" >> reports/kubesec.json || true
        done
        echo -e "${GREEN}✓ Kubesec Kubernetes scan completed${NC}"
    fi
fi

# 6. Generate Summary Report
print_header "6. Generating Summary Report"
cat > reports/summary.txt <<EOF
Security Scanning Report
Generated: $(date)
========================================

Scans Completed:
- Secret Detection (GitLeaks)
- Dependency Vulnerability Scanning
- Static Application Security Testing (SAST)
- Container Image Scanning
- Infrastructure as Code Security

Reports Location: ./reports/

Next Steps:
1. Review all JSON reports in the reports/ directory
2. Prioritize CRITICAL and HIGH severity issues
3. Fix vulnerabilities and re-scan
4. Update dependencies to latest secure versions
5. Remove any hardcoded secrets found

EOF

cat reports/summary.txt

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}All security scans completed!${NC}"
echo -e "${GREEN}Reports saved in: ./reports/${NC}"
echo -e "${GREEN}========================================${NC}"
