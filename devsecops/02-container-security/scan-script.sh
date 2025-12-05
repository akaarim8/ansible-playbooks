#!/bin/bash
# Container Security Scanning Script
# This script demonstrates various scanning techniques

echo "🔍 Container Security Scanning Demo"
echo "===================================="

# Check if Trivy is installed
if ! command -v trivy &> /dev/null; then
    echo "Trivy not installed. Install with:"
    echo "  sudo apt-get install trivy"
    echo ""
    echo "Or use Docker:"
    echo "  docker run aquasec/trivy image nginx:latest"
    exit 1
fi

# Scan a popular image
echo ""
echo "📦 Scanning nginx:latest..."
echo "----------------------------"
trivy image --severity HIGH,CRITICAL nginx:latest

# Scan with exit code (for CI/CD)
echo ""
echo "🚨 Scanning with failure on CRITICAL..."
echo "----------------------------------------"
trivy image --exit-code 1 --severity CRITICAL nginx:latest

# Scan and output JSON
echo ""
echo "📄 Scanning with JSON output..."
echo "-------------------------------"
trivy image --format json -o scan-results.json nginx:alpine
echo "Results saved to scan-results.json"

# Summary
echo ""
echo "✅ Scanning complete!"
echo ""
echo "Common commands:"
echo "  trivy image <image-name>                    # Basic scan"
echo "  trivy image --severity HIGH,CRITICAL <img>  # Only high/critical"
echo "  trivy image --exit-code 1 <img>             # Fail on vulnerabilities"
echo "  trivy fs /path/to/project                   # Scan local files"
