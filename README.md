# war-grizzly-v2
War grizzly

# 🐻 WAR-GRIZZLY-V2

![Version](https://img.shields.io/badge/version-2.0.0-orange)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Docker](https://img.shields.io/badge/docker-ready-blue)
![Kubernetes](https://img.shields.io/badge/kubernetes-ready-blue)

**Author:** Ian Carter Kulani

## ⚠️ Legal Disclaimer

This tool is for **authorized security testing and educational purposes only**. 
Use only on systems you own or have explicit permission to test. 
The author is not responsible for misuse.


## 📋 Features

- 🎯 **500+ Security Commands** - Nmap, Curl, Wget, Netcat, SSH, Netsh
- 🤖 **Multi-Platform Bots** - Discord, Telegram, WhatsApp, Slack, Google Chat
- 🎣 **100+ Phishing Templates** - Social engineering simulation
- 🌊 **Traffic Generation** - ICMP, SYN, UDP, HTTP floods
- 🔍 **Threat Detection** - DOS, DDOS, DOXX, port scans
- 🗺️ **Network Path Mapping** - Traceroute, shortest path analysis
- 🔌 **Port Scanning** - Open/Closed/Filtered with service detection
- ⌨️ **Keylogger** - With screenshot capture (requires consent)
- 📊 **Report Generation** - PDF, HTML, JSON, CSV, XML
- ☁️ **SaaS Ready** - Multi-tenant architecture
- 🐳 **Docker Support** - Alpine-based container
- ☸️ **Kubernetes Ready** - Complete manifests included

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
docker-compose up -d
```


# Option 2: Bash (Linux/macOS)

```bash
chmod +x install.sh
./install.sh
source venv/bin/activate
python3 war_grizzly_v2.py
```
# Option 3: Windows

```bash
install.bat
python war_grizzly_v2.py
````
# Option 4: Manual

# Clone repository
```bash
git clone https://github.com/iancarterkulani/war-grizzly-v2.git
cd war-grizzly-v2
```
# Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows
```

# Install dependencies
```bash
pip install -r requirements.txt
```
# Check requirements
```bash
python requirements-check.py
```
# Run tests
```bash
python test-commands.py
```
# Run
```bash
python war_grizzly_v2.py
```


# 📦 Requirements
* Python 3.8+

* 2GB+ RAM

* 1GB+ disk space

* Linux, macOS, or Windows (WSL recommended)

# System Dependencies

* nmap - Network scanning

* curl - HTTP requests
 
* wget - File downloads
 
* netcat - Network connections
 
* traceroute - Path tracing
 
* dnsutils - DNS queries
 
* whois - WHOIS lookups
 
* openssh-client - SSH

# 🐳 Docker

# Build
```bash
docker build -t war-grizzly-v2 .
```

# Run
```bash
docker run -it --rm \
  -v $(pwd)/data:/app/.war_grizzly_v2 \
  -p 8080:8080 \
  war-grizzly-v2
```
# ☸️ Kubernetes


# Apply all manifests

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/pvc.yaml
kubectl apply -f k8s/serviceaccount.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
kubectl apply -f k8s/hpa.yaml
kubectl apply -f k8s/networkpolicy.yaml
```

# Check status

```bash
kubectl get pods -n war-grizzly
```
# 🧪 Testing

# Quick tests
```bash
python test-commands.py --quick
```

# Full test suite
```bash
python test-commands.py
```
# Requirements check
```bash
python requirements-check.py
```
# Generate report
```bash
python requirements-check.py --report
```

# Star History
