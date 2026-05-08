# GitHub Deployment Checklist ✅

Complete this checklist before deploying your App Permission Auditor project to GitHub.

## Pre-Deployment Setup

- [ ] **Git Installed**: Verify Git is installed
  ```bash
  git --version
  ```

- [ ] **GitHub Account**: You have a GitHub account at github.com

- [ ] **GitHub CLI (Optional)**: For easier deployment
  ```bash
  brew install gh  # macOS
  # or visit https://cli.github.com
  ```

- [ ] **GitHub Authentication**: Authenticated with GitHub
  ```bash
  gh auth login  # If using GitHub CLI
  ```

## Local Configuration

- [ ] **Virtual Environment**: Python venv set up
  ```bash
  cd backend && source venv/bin/activate
  ```

- [ ] **Dependencies Installed**: All requirements.txt packages installed
  ```bash
  pip list | grep Flask  # Should show Flask
  ```

- [ ] **.env File Created**: With VirusTotal API key
  ```bash
  cat backend/.env | grep VIRUSTOTAL
  ```

- [ ] **MongoDB Connection**: Database accessible
  ```bash
  mongosh  # or mongo for older versions
  ```

- [ ] **Flask Server Runs**: Backend starts without errors
  ```bash
  cd backend && python app.py
  # Should see "Running on http://localhost:5000"
  ```

- [ ] **Frontend Server Runs**: HTTP server accessible
  ```bash
  python3 -m http.server 8080
  # Should serve at http://localhost:8080
  ```

## GitHub Deployment Files

- [ ] **.gitignore Created**: File configured correctly
  ```bash
  ls -la .gitignore
  # Should exclude: venv/, __pycache__/, .env, uploads/, etc.
  ```

- [ ] **README.md Created**: Project documentation ready
  ```bash
  ls -la README.md
  # Should contain: features, installation, usage, API docs
  ```

- [ ] **deploy-to-github.sh Executable**: Deployment script ready
  ```bash
  ls -la deploy-to-github.sh
  # Should show: rwxr-xr-x (executable permission)
  ```

- [ ] **GITHUB_DEPLOYMENT_GUIDE.md Available**: Instructions accessible
  ```bash
  ls -la GITHUB_DEPLOYMENT_GUIDE.md
  ```

## Project Documentation

- [ ] **MAJOR_PROJECT_REPORT_FINAL.md**: Full project report (100+ pages)
  ```bash
  ls -la MAJOR_PROJECT_REPORT_FINAL.md
  ```

- [ ] **RUNNABLE_SETUP_GUIDE.md**: Setup instructions ready
  ```bash
  ls -la RUNNABLE_SETUP_GUIDE.md
  ```

- [ ] **API Documentation**: All endpoints documented
  ```bash
  grep -r "POST\|GET\|DELETE\|PUT" MAJOR_PROJECT_REPORT_FINAL.md | head -5
  ```

## Code Quality Checks

- [ ] **No Hardcoded Secrets**: API keys in .env, not in code
  ```bash
  grep -r "VIRUSTOTAL_API_KEY" backend/services/ | grep -v ".env"
  # Should return empty (no hardcoded keys)
  ```

- [ ] **No Large Files**: Nothing over 50MB
  ```bash
  find . -size +50M -type f
  # Should return empty
  ```

- [ ] **No Unnecessary Files**: Cleaned up node_modules, __pycache__, etc.
  ```bash
  ls -la backend/__pycache__
  # May exist but shouldn't be committed (covered by .gitignore)
  ```

## Security Checks

- [ ] **No Public API Keys**: Sensitive data not exposed
  ```bash
  grep -r "api_key\|secret\|password" *.md | grep -v "SETUP\|GUIDE"
  # Should not contain actual values, only placeholders
  ```

- [ ] **No Credentials in Logs**: Log files excluded
  ```bash
  cat .gitignore | grep -E "\.log|logs/"
  ```

- [ ] **Environment Variables Secure**: .env in .gitignore
  ```bash
  cat .gitignore | grep "\.env"
  ```

## Deployment Commands

### Option 1: Using Deployment Script (Recommended)

```bash
# Make sure you're in the project root
cd /Users/mac/Downloads/app_permission_auditor-3

# Run the automated deployment script
./deploy-to-github.sh

# Follow the prompts to complete deployment
```

### Option 2: Manual Git Commands

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: App Permission Auditor project"

# Set default branch to main
git branch -M main

# Option A: With GitHub CLI
gh repo create app-permission-auditor --public --source=. --push

# Option B: Manual - Create repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/app-permission-auditor.git
git push -u origin main
```

## Post-Deployment Setup

After successfully pushing to GitHub:

- [ ] **README.md Visible**: Check GitHub repository home page
  ```
  Visit: https://github.com/YOUR_USERNAME/app-permission-auditor
  ```

- [ ] **Project Files Uploaded**: All code visible on GitHub
  ```bash
  git remote -v
  # Should show your GitHub repository URL
  ```

- [ ] **Commit History Clear**: No sensitive data in commits
  ```bash
  git log --oneline | head -5
  ```

- [ ] **Add License**: Create LICENSE file in repository
  ```bash
  # Use template from GITHUB_DEPLOYMENT_GUIDE.md
  # Or let GitHub generate MIT license
  ```

- [ ] **Add CONTRIBUTING.md**: Contribution guidelines
  ```bash
  # Use template from GITHUB_DEPLOYMENT_GUIDE.md
  ```

## Optional GitHub Enhancements

After initial deployment, consider:

- [ ] **GitHub Pages**: Enable documentation hosting
  - Settings → Pages → Source: main branch
  - Create index.html for documentation

- [ ] **GitHub Actions**: Setup CI/CD pipeline
  - Create `.github/workflows/python-tests.yml` for automated testing

- [ ] **Branch Protection**: Protect main branch
  - Settings → Branches → Add rule for main
  - Require pull request reviews before merge

- [ ] **Code Scanning**: Enable security scanning
  - Settings → Security & analysis → Enable CodeQL

- [ ] **Issues Template**: Create issue templates
  - `.github/ISSUE_TEMPLATE/bug_report.md`
  - `.github/ISSUE_TEMPLATE/feature_request.md`

- [ ] **Release Notes**: Create RELEASES file
  - Document each version's features and fixes

## Troubleshooting

### Common Issues

**Issue: "fatal: not a git repository"**
```bash
# Solution: Initialize git first
git init
```

**Issue: "Permission denied: deploy-to-github.sh"**
```bash
# Solution: Make script executable
chmod +x deploy-to-github.sh
```

**Issue: "Authentication failed"**
```bash
# Solution: Setup GitHub credentials
gh auth login
# Or use SSH key (see GITHUB_DEPLOYMENT_GUIDE.md)
```

**Issue: ".gitignore not working"**
```bash
# Solution: Remove cached files
git rm -r --cached .
git add .
git commit -m "Apply .gitignore rules"
```

**Issue: "File too large (over 100MB)"**
```bash
# Solution: Use GitHub LFS
git lfs install
git lfs track "*.apk"
git add .gitattributes
git push
```

## Deployment Completion Verification

When all checks are complete, verify success:

```bash
# Check git remote
git remote -v

# Check commit history
git log --oneline

# Check GitHub repository
# Visit: https://github.com/YOUR_USERNAME/app-permission-auditor

# Verify all files are present in GitHub
# Expected directories: backend/, js/, database/, mongo_data/, etc.
```

## Next Steps

1. **Share Repository**: Share GitHub link with team/community
2. **Submit Project**: Use repository URL for academic submission
3. **Enable Issues**: Allow community bug reports
4. **Watch/Star**: Encourage others to watch and star the project
5. **Contribute**: Review and merge pull requests from contributors

---

## Deployment Summary

| Task | Status | Command |
|------|--------|---------|
| Git Initialization | ✅ | `git init` |
| Files Added | ✅ | `git add .` |
| Initial Commit | ✅ | `git commit -m "Initial commit"` |
| GitHub Repo Created | ⏳ | `gh repo create` or visit github.com/new |
| Remote Added | ⏳ | `git remote add origin <URL>` |
| Push to Main | ⏳ | `git push -u origin main` |
| Documentation Added | ⏳ | Create README, LICENSE, CONTRIBUTING |
| Repository Published | ⏳ | Visit GitHub URL to verify |

**Good luck with your deployment! 🚀**
