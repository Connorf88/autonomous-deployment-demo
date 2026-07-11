# 🚀 Complete Setup Guide

A step-by-step guide to get your autonomous deployment demo live on GitHub and deployed to the internet.

---

## Part 1: Local Setup & Testing

### Step 1: Clone or Create Repository

```bash
# Option A: Clone this template
git clone https://github.com/YOUR_USERNAME/autonomous-deployment-demo.git
cd autonomous-deployment-demo

# Option B: Create from scratch
mkdir autonomous-deployment-demo
cd autonomous-deployment-demo
git init
```

### Step 2: Verify Prerequisites

```bash
# Check Docker
docker --version
# Expected: Docker version 20.10.0 or higher

# Check Docker Compose
docker-compose --version
# Expected: Docker Compose version 2.0.0 or higher

# Check Python
python3 --version
# Expected: Python 3.11 or higher

# Check Git
git --version
# Expected: git version 2.30.0 or higher
```

### Step 3: Build & Run Locally

```bash
# Build the Docker image
docker-compose up --build

# In another terminal, test the application
curl http://localhost:5000
curl http://localhost:5000/api/health
curl http://localhost:5000/api/info

# View logs
docker-compose logs -f app

# Stop
docker-compose down
```

### Step 4: Verify All Files Are Present

```bash
# Check project structure
ls -la
# Should show:
# - app.py
# - requirements.txt
# - Dockerfile
# - docker-compose.yml
# - .github/workflows/deploy.yml
# - templates/index.html
# - README.md
# - LICENSE
# - .gitignore
# - .dockerignore
```

---

## Part 2: GitHub Setup

### Step 1: Create GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. **Repository name:** `autonomous-deployment-demo`
3. **Description:** `Production-grade CI/CD demo with Docker and GitHub Actions`
4. **Public** (important — for portfolio visibility)
5. Do NOT initialize with README (you already have one)
6. Click "Create repository"

### Step 2: Push Code to GitHub

```bash
# Navigate to your local project
cd autonomous-deployment-demo

# Configure Git (if not already done)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Add all files
git add .

# Commit
git commit -m "Initial commit: Autonomous deployment demo with Docker and GitHub Actions"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/autonomous-deployment-demo.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 3: Verify on GitHub

- Visit https://github.com/YOUR_USERNAME/autonomous-deployment-demo
- Confirm all files are present
- Check that README.md displays correctly
- Verify `.github/workflows/deploy.yml` is there

### Step 4: Enable GitHub Actions

1. Go to your repository
2. Click **Settings** tab
3. Click **Actions** > **General**
4. Under "Actions permissions," select **Allow all actions and reusable workflows**
5. Save

### Step 5: Update Repository Settings

1. Go to **Settings**
2. Scroll to **About** section (right side)
3. Add description: "Production CI/CD demo with Docker, GitHub Actions, and automated deployments"
4. Add topics: `docker`, `cicd`, `github-actions`, `kubernetes`, `devops`
5. Check "Use as template" if you want others to use it
6. Save

---

## Part 3: Enable GitHub Container Registry

### Step 1: Create Personal Access Token

1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
2. Click **Generate new token** > **Generate new token (classic)**
3. Name: `GITHUB_TOKEN_DOCKER`
4. Expiration: 90 days (or your preference)
5. Scopes to check:
   - ✅ `write:packages`
   - ✅ `read:packages`
   - ✅ `delete:packages`
6. Generate and **copy the token** (save it somewhere safe)

### Step 2: Add Token to Repository Secrets

1. Go to your repository
2. Click **Settings** > **Secrets and variables** > **Actions**
3. Click **New repository secret**
4. Name: `GITHUB_TOKEN`
5. Value: Paste your token from Step 1
6. Click "Add secret"

> ⚠️ The workflow uses `secrets.GITHUB_TOKEN` which is auto-generated. The token above is optional but helps for private registries.

---

## Part 4: Verify CI/CD Pipeline

### Step 1: Make a Test Commit

```bash
# Make a small change to trigger the workflow
echo "# Deployed at: $(date)" >> README.md

# Commit and push
git add README.md
git commit -m "Test CI/CD pipeline trigger"
git push origin main
```

### Step 2: Monitor Workflow Execution

1. Go to your repository
2. Click **Actions** tab
3. Click the latest "Build & Deploy" workflow
4. Watch the jobs execute:
   - ✅ Build and Push
   - ✅ Test
   - ✅ Security
   - ✅ Deploy (will show warning if RENDER_DEPLOY_HOOK not set)
5. Each job should show ✅ Passed

### Step 3: Verify Image Was Pushed to GHCR

```bash
# Check if image exists in registry
# Visit: https://github.com/YOUR_USERNAME/autonomous-deployment-demo/pkgs/container/autonomous-deployment-demo

# Or via docker CLI:
echo $GITHUB_TOKEN | docker login ghcr.io -u YOUR_USERNAME --password-stdin
docker pull ghcr.io/YOUR_USERNAME/autonomous-deployment-demo:main
```

---

## Part 5: Deployment Setup (Choose One - All 100% FREE)

⚠️ **IMPORTANT:** All options below are completely free. No credit card required, no hidden charges, no trial periods.

### ⭐ Option A: Render (Recommended - Easiest)

**Status:** ✅ 100% FREE forever | No credit card needed
- Free tier: 750 hours/month (your app uses ~21 hours/month)
- Stays online 24/7, no shutdown delays
- Most popular choice for portfolios

#### 1. Create Render Account
- Go to [render.com](https://render.com)
- Sign up with GitHub
- **No credit card required**
- Authorize Render to access your repositories

#### 2. Create Web Service
1. Click **New** > **Web Service**
2. **Connect repository** > Select `autonomous-deployment-demo`
3. Configure:
   - **Name:** `autonomous-demo`
   - **Environment:** Docker
   - **Plan:** Free
4. Click **Create Web Service**
5. Wait for deployment (2-3 minutes)

#### 3. Get Deployment Hook
1. Go to service settings
2. Scroll to **Deploy Hook**
3. Copy the URL (looks like: `https://api.render.com/deploy/...`)

#### 4. Add Hook to GitHub Secrets
1. Go to your GitHub repository
2. **Settings** > **Secrets and variables** > **Actions**
3. **New repository secret**
4. Name: `RENDER_DEPLOY_HOOK`
5. Value: Paste the deploy hook URL
6. Save

#### 5. Test Deployment
```bash
# Push a commit
echo "# Test deployment: $(date)" >> README.md
git add README.md
git commit -m "Test Render deployment"
git push origin main
```

- GitHub Actions will run
- When it completes, Render will be triggered
- Your app will redeploy automatically

#### 6. Get Live URL
- Go to https://dashboard.render.com
- Click your service name
- Copy the URL (looks like: `https://autonomous-demo-xxxxx.onrender.com`)
- Test: `https://your-app-url.onrender.com/api/health`

---

### Option B: Deploy to Railway

#### 1. Create Railway Account
- Go to [railway.app](https://railway.app)
- Sign up with GitHub
- Authorize Railway

#### 2. Create New Project
1. Click **New Project** > **Deploy from GitHub repo**
2. Select `autonomous-deployment-demo`
3. Railway auto-detects Docker
4. Click **Deploy**

#### 3. Configure Environment
1. Go to **Variables**
2. Add:
   - `ENVIRONMENT` = `production`
   - `PORT` = `8080` (Railway uses 8080)
3. Save

#### 4. Get Live URL
- Click **Deployments** tab
- Your URL is shown at the top
- Test: `https://your-app-url.up.railway.app/api/health`

---

### Option C: Deploy to Fly.io

#### 1. Install flyctl
```bash
# macOS
brew install flyctl

# Linux
curl -L https://fly.io/install.sh | sh

# Windows
iwr https://fly.io/install.ps1 -useb | iex
```

#### 2. Create Account
```bash
flyctl auth signup
# Or if you have account:
flyctl auth login
```

#### 3. Launch Project
```bash
cd autonomous-deployment-demo
flyctl launch

# When prompted:
# - App name: autonomous-demo
# - Postgres: No
# - Redis: No
# - Deploy now: Yes
```

#### 4. Get Live URL
```bash
flyctl open
# Or get URL with:
flyctl status
```

---

## Part 6: Update README with Live URL

### 1. Edit your README

```bash
# Open README.md
nano README.md
# Or use your editor
```

### 2. Replace placeholders

Find and replace:
- `YOUR_USERNAME` → Your actual GitHub username
- `your-app-url.onrender.com` → Your actual deployment URL

### 3. Example update

```markdown
## 🚀 Quick Start

View the **[Live Demo](https://autonomous-demo-xxxxx.onrender.com/)**

Or deploy locally:
```bash
docker-compose up --build
```
```

### 4. Commit and push

```bash
git add README.md
git commit -m "Update README with live demo URL"
git push origin main
```

---

## Part 7: Create GitHub Profile README

### 1. Create Username Repository

1. Go to [github.com/new](https://github.com/new)
2. **Repository name:** `YOUR_USERNAME` (must match your username exactly)
3. Make it **Public**
4. Check "Add a README file"
5. Create

### 2. Add Profile Content

1. Edit the README.md
2. Copy content from `PROFILE_README.md` (in this project)
3. Replace placeholders:
   - `YOUR_USERNAME` → your username
   - `[Your Name]` → your name
   - `your.email@example.com` → your email
   - Links and contact info
4. Commit

### 3. Verify Profile

- Visit your GitHub profile (github.com/YOUR_USERNAME)
- Your new README should be visible

---

## Part 8: Test Everything

### Test 1: GitHub Actions
```bash
# Make a small commit
echo "# Last tested: $(date)" > test.txt
git add test.txt
git commit -m "Test workflow"
git push origin main

# Check Actions tab - workflow should run
```

### Test 2: Deployment
- After workflow completes, check your live URL
- It should show the latest version
- Refresh to see real-time updates

### Test 3: API Endpoints
```bash
# Replace with your live URL
LIVE_URL="https://your-app-url.onrender.com"

curl $LIVE_URL/api/health
curl $LIVE_URL/api/info
curl $LIVE_URL/api/metrics
```

### Test 4: Health Check
```bash
# Should return 200 and healthy status
curl -v $LIVE_URL/api/health
```

---

## Troubleshooting

### GitHub Actions Not Running
- ✅ Verify Actions is enabled in Settings
- ✅ Check `.github/workflows/deploy.yml` is committed
- ✅ Look for errors in Actions tab

### Docker Image Not Building
```bash
# Local test
docker build -t test:local .

# If it fails, check:
# - All files present
# - No syntax errors in Dockerfile
# - Docker daemon running
```

### Deployment Not Triggering
- ✅ Check `RENDER_DEPLOY_HOOK` secret is set correctly
- ✅ Verify workflow reaches "Deploy" job
- ✅ Check Render/Railway/Fly.io logs

### Live App Shows Old Version
- ✅ Hard refresh browser (Ctrl+Shift+R)
- ✅ Check deployment logs
- ✅ Verify new image was pushed to registry

---

## Final Checklist

- [ ] Code pushed to GitHub (main branch)
- [ ] Repository is Public
- [ ] README displays correctly
- [ ] GitHub Actions workflow runs successfully
- [ ] Docker image builds without errors
- [ ] Image is pushed to GHCR
- [ ] Deployment platform configured
- [ ] Live URL is working
- [ ] `/api/health` endpoint responds
- [ ] Dashboard displays correct version
- [ ] Profile README is set up
- [ ] All placeholder text replaced
- [ ] Badges show in README

---

## Next Steps

1. **Share your portfolio**
   - Add link to LinkedIn
   - Include in resume/CV
   - Show in interviews

2. **Enhance the project**
   - Add Kubernetes manifests
   - Implement staging environment
   - Add database integration
   - Improve dashboard UI

3. **Create additional projects**
   - Multi-tier application
   - Infrastructure as Code repo
   - Kubernetes deployment
   - Monitoring/observability stack

---

## Quick Commands Reference

```bash
# Local development
docker-compose up --build      # Start app
docker-compose down            # Stop app
docker-compose logs -f app     # View logs

# GitHub
git push origin main           # Push changes
git status                     # Check status

# Deployment
curl http://localhost:5000    # Test local
curl https://your-url/api/health  # Test live
```

---

**Congratulations! 🎉 Your autonomous deployment demo is now live!**

Next time you commit to main branch, watch it automatically build, test, and deploy.

For interviews, explain:
- How you containerized the application
- Why you chose multi-stage builds
- How GitHub Actions automates the pipeline
- What happens from commit to live deployment

Good luck! 🚀

