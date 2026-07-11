# Multi-stage Docker build for optimal image size and security
# This demonstrates best practices for production deployments

# ============================================================================
# STAGE 1: Builder
# ============================================================================
FROM python:3.11-slim as builder

LABEL maintainer="Your Name <your.email@example.com>"
LABEL description="Autonomous Deployment Demo - CI/CD Pipeline Showcase"

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Create wheels for faster installation in final stage
RUN pip install --user --no-cache-dir --no-warn-script-location -r requirements.txt

# ============================================================================
# STAGE 2: Runtime (Production Image)
# ============================================================================
FROM python:3.11-slim

WORKDIR /app

# Install only runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user for security
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Copy Python dependencies from builder
COPY --from=builder /root/.local /home/appuser/.local

# Copy application code
COPY --chown=appuser:appuser . .

# Set environment variables
ENV PATH=/home/appuser/.local/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PORT=5000 \
    ENVIRONMENT=production

# Build arguments (passed from GitHub Actions)
ARG APP_VERSION=1.0.0
ARG COMMIT_HASH=unknown
ARG BUILD_TIMESTAMP=unknown
ARG PYTHON_VERSION=3.11
ARG DOCKER_IMAGE=autonomous-demo:latest

# Set build args as environment variables
ENV APP_VERSION=${APP_VERSION} \
    COMMIT_HASH=${COMMIT_HASH} \
    BUILD_TIMESTAMP=${BUILD_TIMESTAMP} \
    PYTHON_VERSION=${PYTHON_VERSION} \
    DOCKER_IMAGE=${DOCKER_IMAGE}

# Switch to non-root user
USER appuser

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/api/health || exit 1

# Run application with gunicorn
CMD ["gunicorn", \
     "--bind", "0.0.0.0:5000", \
     "--workers", "4", \
     "--timeout", "60", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "app:app"]

# ============================================================================
# Build info for reference:
# docker build -t autonomous-demo:latest \
#   --build-arg APP_VERSION=1.0.0 \
#   --build-arg COMMIT_HASH=$(git rev-parse --short HEAD) \
#   --build-arg BUILD_TIMESTAMP=$(date -u +'%Y-%m-%dT%H:%M:%SZ') \
#   .
# ============================================================================
