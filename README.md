# 🚀 Autonomous Deployment Demo

[![Build & Deploy](https://github.com/YOUR_USERNAME/autonomous-deployment-demo/actions/workflows/deploy.yml/badge.svg)](https://github.com/YOUR_USERNAME/autonomous-deployment-demo/actions)
[![Docker Image](https://ghcr.io/badges/YOUR_USERNAME/autonomous-deployment-demo:latest.svg)](https://github.com/YOUR_USERNAME/autonomous-deployment-demo/pkgs/container/autonomous-deployment-demo)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: flake8](https://img.shields.io/badge/code%20style-flake8-blue)](https://github.com/PyCQA/flake8)

> **A production-grade CI/CD demonstration** showcasing autonomous project transfer through containerization, GitHub Actions automation, and continuous deployment to production.

## 📌 Overview

This project demonstrates industry best practices in containerization and CI/CD pipelines. When you push code to the `main` branch:

1. **Code changes** trigger a GitHub Actions workflow automatically
2. **Multi-stage Docker build** creates an optimized container image
3. **Image is pushed** to GitHub Container Registry (GHCR)
4. **Production deployment** automatically pulls and runs the new version
5. **Live dashboard** reflects version changes in real-time

The result: **Zero-downtime deployments with minimal human intervention.**

## 🎯 Key Features

- ✅ **Multi-stage Docker builds** — Optimized for size and security
- ✅ **GitHub Actions CI/CD** — Fully automated build, test, and deploy
- ✅ **Health checks** — Container and application-level monitoring
- ✅ **Security scanning** — Trivy vulnerability scanning on every build
- ✅ **Environment management** — Development, staging, and production configs
- ✅ **Non-root containerization** — Runs as unprivileged user
- ✅ **Comprehensive logging** — Structured application logging
- ✅ **Live dashboard** — Beautiful real-time status page
- ✅ **REST API endpoints** — Health, info, and metrics endpoints

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                       GitHub Repository                         │
└────────────────────┬──────────────────────────────────────────┘
                     │
                     │ Push to main branch
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              GitHub Actions Workflow                             │
├─────────────────────────────────────────────────────────────────┤
│ ┌─────────────────┐  ┌──────────────────┐  ┌─────────────────┐ │
│ │   Build Job     │  │   Test Job       │  │  Security Job   │ │
│ │ - Docker Build  │  │ - Linting        │  │ - Trivy Scan    │ │
│ │ - Push to GHCR  │  │ - Unit tests     │  │ - SARIF upload  │ │
│ └────────┬────────┘  └──────────────────┘  └─────────────────┘ │
│          │                                                       │
│          └──────────────┬───────────────────────────────────────┤
│                         ▼                                        │
│                  ┌─────────────────┐                            │
│                  │  Deploy Job     │                            │
│                  │ - Trigger deploy│                            │
│                  │ - Webhook call  │                            │
│                  └────────┬────────┘                            │
└─────────────────────────┼─────────────────────────────────────┘
                          │
                          │ Deploy webhook
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│           Deployment Platform (Render/Railway)                  │
├─────────────────────────────────────────────────────────────────┤
│ - Pulls new image from GHCR                                     │
│ - Replaces running container                                    │
│ - Redirects traffic to new version                              │
└─────────────────────────────────────────────────────────────────┘
                          │
                          │ Live application
                          ▼
┌─────────────────────────────────────────────────────────────────┐
│              Live Application Dashboard                         │
│  - Displays current version                                     │
│  - Shows deployment timestamp                                   │
│  - Reflects commit hash                                         │
│  - Real-time updates every 10 seconds                           │
└─────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- [Docker](https://www.docker.com/products/docker-desktop) (v20.10+)
- [Docker Compose](https://docs.docker.com/compose/install/) (v2.0+)
- Python 3.11+ (for local development)
- Git

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/autonomous-deployment-demo.git
   cd autonomous-deployment-demo
   ```

2. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - Dashboard: http://localhost:5000
   - Health check: http://localhost:5000/api/health
   - Application info: http://localhost:5000/api/info
   - Metrics: http://localhost:5000/api/metrics

4. **View logs**
   ```bash
   docker-compose logs -f app
   ```

5. **Stop the application**
   ```bash
   docker-compose down
   ```

### Building Docker Image Manually

```bash
# Build with metadata
docker build \
  --build-arg APP_VERSION=1.0.0 \
  --build-arg COMMIT_HASH=$(git rev-parse --short HEAD) \
  --build-arg BUILD_TIMESTAMP=$(date -u +'%Y-%m-%dT%H:%M:%SZ') \
  -t autonomous-demo:latest \
  .

# Run the image
docker run -p 5000:5000 autonomous-demo:latest

# Push to GitHub Container Registry
echo $GITHUB_TOKEN | docker login ghcr.io -u USERNAME --password-stdin
docker tag autonomous-demo:latest ghcr.io/YOUR_USERNAME/autonomous-deployment-demo:latest
docker push ghcr.io/YOUR_USERNAME/autonomous-deployment-demo:latest
```

## 📖 API Endpoints

| Endpoint | Method | Purpose | Response |
|----------|--------|---------|----------|
| `/` | GET | Main dashboard | HTML page with deployment info |
| `/api/health` | GET | Health check for orchestration | JSON `{status: "healthy"}` |
| `/api/info` | GET | Detailed app info | JSON with version, commit, environment |
| `/api/metrics` | GET | Service metrics | JSON with uptime and status info |

### Health Check Example
```bash
curl http://localhost:5000/api/health
```

Response:
```json
{
  "status": "healthy",
  "version": "1.0.0-abc123d",
  "timestamp": "2024-01-15T14:30:45.123456Z"
}
```

## 🔄 CI/CD Pipeline Breakdown

### Workflow Triggers
- ✅ Push to `main` branch
- ✅ Push to `develop` branch
- ✅ Pull requests to `main`
- ✅ Manual trigger via GitHub Actions UI

### Jobs

**1. Build & Push**
- Builds multi-stage Docker image
- Extracts commit hash and timestamp
- Pushes to GitHub Container Registry
- Caches layers for faster rebuilds

**2. Test**
- Installs Python dependencies
- Runs linting checks (flake8, pylint)
- Smoke tests application imports

**3. Security**
- Scans Docker image with Trivy
- Reports vulnerabilities
- Uploads results to GitHub Security tab

**4. Deploy** (main branch only)
- Calls deployment webhook
- Triggers platform to pull new image
- Handles zero-downtime updates

**5. Status**
- Reports overall workflow status
- Summarizes results

## 🐳 Docker Best Practices Demonstrated

### Multi-Stage Build
```dockerfile
# Stage 1: Builder (large, intermediate)
FROM python:3.11-slim as builder
RUN pip install --user -r requirements.txt

# Stage 2: Runtime (small, final)
FROM python:3.11-slim
COPY --from=builder /root/.local /home/appuser/.local
```

**Benefits:**
- Smaller final image (no build tools)
- Faster deployments
- Better security posture

### Security Features
- ✅ Non-root user (`appuser`)
- ✅ Read-only filesystem (where applicable)
- ✅ Minimal base image (`python:3.11-slim`)
- ✅ No unnecessary packages
- ✅ Health checks configured

### Image Optimization
- Multi-stage builds reduce size
- Layer caching for faster rebuilds
- `.dockerignore` excludes unnecessary files

## 📊 Image Analysis

```bash
# View image layers
docker history autonomous-demo:latest

# Check image size
docker images autonomous-demo:latest

# Typical size: ~150MB (optimized with slim base image)
```

## 🌐 100% FREE Deployment Platforms (No Credit Card Required)

### ⭐ Option 1: Render (Recommended - Easiest)
**Status:** ✅ Completely FREE forever | No credit card needed
1. Sign up at [render.com](https://render.com)
2. Create a new Web Service
3. Connect your GitHub repository
4. Set environment to "Docker"
5. Get the deploy webhook URL
6. Add webhook URL to GitHub Secrets as `RENDER_DEPLOY_HOOK`

**Why:** Free tier includes 750 hours/month (25 hours/day). Your app uses ~21 hours/month. No time limits, no shutdown delays. Stays online 24/7.

### Alternative Option 2: Fly.io
**Status:** ✅ Completely FREE forever | No credit card needed

Generous free tier: 3 shared-cpu-1x VMs. Your app uses 1 VM.

1. Sign up at [fly.io](https://fly.io)
2. Install `flyctl` (free tool)
3. Run `fly launch` in project directory
4. Deploy with `fly deploy`

**Why:** Professional platform, generous free tier, stays online forever.

### Alternative Option 3: Koyeb
**Status:** ✅ Completely FREE forever | No credit card needed

Free tier: Deploy from GitHub, auto-deploy on push, 100GB bandwidth/month.

1. Sign up at [koyeb.com](https://koyeb.com)
2. Connect GitHub repository
3. Create app, select Docker
4. Deploy automatically

**Why:** Simplest setup, automatic GitHub integration, genuinely free.

---

**❌ DO NOT USE THESE:**
- Railway (limited $5 credit, then paid)
- Heroku (free tier removed in 2022, now $7+/month)
- AWS, Azure, GCP (complex billing, can get expensive)

**✅ RECOMMENDED (100% Free):**
- Render (easiest, most popular)
- Fly.io (most generous free tier)
- Koyeb (simplest setup)

## 🔐 Secrets & Environment Variables

### GitHub Secrets Needed
```
RENDER_DEPLOY_HOOK    # Deployment webhook URL (if using Render)
```

### Environment Variables
| Variable | Default | Used In |
|----------|---------|---------|
| `APP_VERSION` | `1.0.0` | Application info |
| `COMMIT_HASH` | Git commit hash | Version display |
| `BUILD_TIMESTAMP` | Build time | Deployment timestamp |
| `ENVIRONMENT` | `production` | Feature flags |
| `PORT` | `5000` | Application port |

## 📝 File Structure

```
autonomous-deployment-demo/
├── .github/
│   └── workflows/
│       └── deploy.yml              # CI/CD pipeline
├── templates/
│   └── index.html                  # Dashboard UI
├── app.py                          # Flask application
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Multi-stage build
├── docker-compose.yml              # Local development
├── .dockerignore                   # Docker build ignores
├── .gitignore                      # Git ignores
└── README.md                       # This file
```

## 🧪 Testing Locally

### Test the Docker build
```bash
# Build
docker build -t test:local .

# Run
docker run -p 5000:5000 test:local

# Check health
curl http://localhost:5000/api/health
```

### Simulate GitHub Actions locally
```bash
# Install act: https://github.com/nektos/act
act -j build-and-push
```

## 📈 Monitoring & Logs

### View application logs
```bash
# Docker Compose
docker-compose logs -f app

# Docker
docker logs -f <container-id>

# Kubernetes (if deployed)
kubectl logs -f deployment/autonomous-demo
```

### Check application health
```bash
# Simple curl
curl http://localhost:5000/api/health

# With verbose output
curl -v http://localhost:5000/api/health
```

## 🔧 Troubleshooting

### Image won't build
```bash
# Check Docker daemon
docker version

# Clean build (no cache)
docker build --no-cache -t autonomous-demo:latest .
```

### Container won't start
```bash
# Check logs
docker logs <container-id>

# Inspect image
docker inspect autonomous-demo:latest

# Check port availability
lsof -i :5000
```

### Deployment not triggering
- Verify GitHub Actions is enabled in repository settings
- Check workflow file syntax: `git push` should trigger
- View Actions tab for error details
- Verify secrets are set: Settings > Secrets

## 📚 Learning Resources

- [Docker Documentation](https://docs.docker.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Flask Framework](https://flask.palletsprojects.com/)
- [Container Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [12 Factor App](https://12factor.net/)

## 🎓 What Recruiters See

When recruiters view this repository, they evaluate:

✅ **Code Quality**
- Clean, readable Python code
- Proper error handling
- Logging best practices

✅ **DevOps Skills**
- Multi-stage Docker builds
- Security practices (non-root user, health checks)
- Image optimization

✅ **CI/CD Knowledge**
- GitHub Actions workflow configuration
- Automated build and deployment
- Security scanning integration

✅ **Professional Presentation**
- Comprehensive README
- Architecture diagrams
- Live demo (working application)
- Clear setup instructions

✅ **Communication**
- Well-documented code
- Badges showing build status
- Example API responses
- Troubleshooting section

## 🤝 Contributing

This is a portfolio project, but improvements are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Create Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ✉️ Contact

- **GitHub**: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- **Email**: your.email@example.com
- **LinkedIn**: [Your Profile](https://linkedin.com/in/yourprofile)

---

**⭐ If this project helped you learn about Docker and CI/CD, please consider starring it!**

## 🚀 Next Steps

1. **Fork this template** to create your own version
2. **Push to GitHub** with your username
3. **Set up deployment platform** (Render/Railway/Fly.io)
4. **Add to your portfolio** and LinkedIn
5. **Share in interviews** when discussing DevOps experience

---

*Last updated: January 2024*
*Built with ❤️ for DevOps learners and career starters*
