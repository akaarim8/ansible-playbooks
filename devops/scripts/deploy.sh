#!/bin/bash
# Simple deployment script
# This automates the process of deploying your application

set -e  # Exit on any error

echo "🚀 Starting deployment..."

# Step 1: Run tests
echo "📋 Running tests..."
npm test

# Step 2: Build Docker image
echo "🐳 Building Docker image..."
docker build -t my-app:latest .

# Step 3: Stop old container
echo "🛑 Stopping old container..."
docker stop my-app || true
docker rm my-app || true

# Step 4: Start new container
echo "✅ Starting new container..."
docker run -d -p 3000:3000 --name my-app my-app:latest

echo "🎉 Deployment complete!"
echo "Your app is running at http://localhost:3000"
