#!/bin/bash

# App Permission Auditor - GitHub Deployment Script
# This script automates the deployment of the project to GitHub

set -e

echo "=========================================="
echo "App Permission Auditor - GitHub Deployment"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo -e "${RED}Error: Git is not installed. Please install Git first.${NC}"
    exit 1
fi

# Check if GitHub CLI is installed
if ! command -v gh &> /dev/null; then
    echo -e "${YELLOW}Warning: GitHub CLI (gh) is not installed. You'll need to create the repository manually.${NC}"
    echo "Visit: https://github.com/new"
    echo ""
fi

# Get repository name
read -p "Enter GitHub repository name (default: app-permission-auditor): " REPO_NAME
REPO_NAME=${REPO_NAME:-app-permission-auditor}

# Get GitHub username
read -p "Enter your GitHub username: " GITHUB_USER

# Check if authenticated with GitHub
if command -v gh &> /dev/null; then
    if ! gh auth status &> /dev/null; then
        echo -e "${YELLOW}Not authenticated with GitHub. Please authenticate:${NC}"
        gh auth login
    fi
fi

echo ""
echo -e "${GREEN}Step 1: Initializing Git Repository${NC}"
if [ -d ".git" ]; then
    echo "Git repository already initialized"
else
    git init
    echo "✓ Git repository initialized"
fi

echo ""
echo -e "${GREEN}Step 2: Adding Files${NC}"
git add .
echo "✓ Files added to staging area"

echo ""
echo -e "${GREEN}Step 3: Creating Initial Commit${NC}"
git config user.email "${GITHUB_USER}@users.noreply.github.com" 2>/dev/null || true
git config user.name "${GITHUB_USER}" 2>/dev/null || true
git commit -m "Initial commit: App Permission Auditor project" || echo "Files already committed"
echo "✓ Initial commit created"

echo ""
echo -e "${GREEN}Step 4: Setting Default Branch${NC}"
git branch -M main
echo "✓ Default branch set to main"

echo ""
if command -v gh &> /dev/null; then
    echo -e "${GREEN}Step 5: Creating GitHub Repository${NC}"
    if gh repo create "${REPO_NAME}" --public --source=. --remote=origin --push 2>/dev/null; then
        echo "✓ GitHub repository created and code pushed"
        echo ""
        echo -e "${GREEN}Deployment Complete!${NC}"
        echo "Repository: https://github.com/${GITHUB_USER}/${REPO_NAME}"
        echo ""
        echo "Next steps:"
        echo "1. Visit https://github.com/${GITHUB_USER}/${REPO_NAME}"
        echo "2. Add README.md, LICENSE, and CONTRIBUTING.md (templates in GITHUB_DEPLOYMENT_GUIDE.md)"
        echo "3. Enable GitHub Pages for documentation (optional)"
        echo "4. Setup GitHub Actions for CI/CD (optional)"
        exit 0
    else
        echo -e "${YELLOW}Could not create repository with gh. Follow manual steps below:${NC}"
    fi
else
    echo -e "${YELLOW}GitHub CLI not available. Follow manual steps below:${NC}"
fi

echo ""
echo -e "${YELLOW}Manual Steps:${NC}"
echo "1. Visit https://github.com/new"
echo "2. Create a new repository named: ${REPO_NAME}"
echo "3. Copy the HTTPS or SSH URL from the repository"
echo "4. Run the following command:"
echo ""
echo "   git remote add origin <paste-the-url-here>"
echo "   git push -u origin main"
echo ""
echo -e "${GREEN}After pushing:${NC}"
echo "1. Add README.md to your repository"
echo "2. Add LICENSE file (MIT license template provided)"
echo "3. Add CONTRIBUTING.md for contribution guidelines"
echo ""
