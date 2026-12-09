# WAR-GRIZZLY-V1 - Full Dockerfile (Debian-based)
# Author: Ian Carter Kulani
# Version: 1.0.0

FROM python:3.11-slim-bookworm

LABEL maintainer="Ian Carter Kulani"
LABEL version="1.0.0"
LABEL description="WAR-GRIZZLY-V1 - Cyber Command Platform"

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    # Networking tools
    iputils-ping \
    traceroute \
    netcat-openbsd \
    curl \
    wget \
    dnsutils \
    net-tools \
    iproute2 \
    # Scanning tools
    nmap \
    # SSH
    openssh-client \
    # Build dependencies
    gcc \
    g++ \
    make \
    libffi-dev \
    libssl-dev \
    libpcap-dev \
    # Other utilities
    git \
    vim \
    less \
    procps \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN groupadd -r grizzly && useradd -r -g grizzly -m -d /home/grizzly grizzly

# Set working directory
WORKDIR /app

# Copy requirements first (for better caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY war_grizzly_v1.py .
COPY requirements-check.py .
COPY .env.example .env 2>/dev/null || true

# Create necessary directories
RUN mkdir -p /app/.war_grizzly_v1 \
             /app/war_grizzly_reports \
             /app/.war_grizzly_v1/phishing_pages \
             /app/.war_grizzly_v1/captured_credentials \
             /app/.war_grizzly_v1/ssh_keys \
             /app/.war_grizzly_v1/traffic_logs \
             /app/.war_grizzly_v1/temp \
             /app/.war_grizzly_v1/web_templates \
             /app/.war_grizzly_v1/sessions \
             /app/.war_grizzly_v1/threat_logs \
             /app/.war_grizzly_v1/network_maps \
             /app/.war_grizzly_v1/reports && \
    chown -R grizzly:grizzly /app

# Switch to non-root user
USER grizzly

# Expose ports
EXPOSE 8080 8443

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import socket; s = socket.socket(); s.connect(('localhost', 8080)); s.close()" || exit 1

# Default command
CMD ["python", "war_grizzly_v1.py"]
