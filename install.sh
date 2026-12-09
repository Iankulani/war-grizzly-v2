#!/bin/bash
# WAR-GRIZZLY-V1 - Bash Installation Script
# Author: Ian Carter Kulani
# Version: 1.0.0

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'
BOLD='\033[1m'

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${SCRIPT_DIR}/venv"
PYTHON_CMD="python3"
MIN_PYTHON_VERSION="3.8"

print_banner() {
    echo -e "${CYAN}"
    cat << "EOF"
╔══════════════════════════════════════════════════════════════╗
║     WAR-GRIZZLY-V1 - Installation Script                     ║
║     Author: Ian Carter Kulani                                ║
╚══════════════════════════════════════════════════════════════╝
EOF
    echo -e "${NC}"
}

log_info() {
    echo -e "${CYAN}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
}

check_root() {
    if [[ $EUID -eq 0 ]]; then
        log_warning "Running as root is not recommended"
    fi
}

check_os() {
    log_info "Detecting operating system..."
    
    if [[ -f /etc/os-release ]]; then
        . /etc/os-release
        OS=$ID
        VER=$VERSION_ID
    elif [[ -f /etc/debian_version ]]; then
        OS="debian"
    elif [[ -f /etc/redhat-release ]]; then
        OS="rhel"
    elif [[ "$(uname)" == "Darwin" ]]; then
        OS="macos"
    else
        OS="unknown"
    fi
    
    log_success "Detected OS: $OS"
}

check_python() {
    log_info "Checking Python installation..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
        log_success "Python $PYTHON_VERSION found"
        
        # Check version
        PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
        PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
        
        if [[ $PYTHON_MAJOR -lt 3 ]] || [[ $PYTHON_MAJOR -eq 3 && $PYTHON_MINOR -lt 8 ]]; then
            log_error "Python 3.8+ required, found $PYTHON_VERSION"
            exit 1
        fi
    else
        log_error "Python 3 not found"
        log_info "Please install Python 3.8+ and try again"
        exit 1
    fi
}

install_system_deps() {
    log_info "Installing system dependencies..."
    
    case $OS in
        ubuntu|debian)
            sudo apt-get update
            sudo apt-get install -y \
                python3-pip \
                python3-venv \
                python3-dev \
                build-essential \
                libssl-dev \
                libffi-dev \
                libpcap-dev \
                nmap \
                curl \
                wget \
                git \
                traceroute \
                netcat-openbsd \
                dnsutils \
                net-tools
            ;;
        fedora|rhel|centos)
            sudo dnf install -y \
                python3-pip \
                python3-devel \
                gcc \
                gcc-c++ \
                make \
                openssl-devel \
                libffi-devel \
                libpcap-devel \
                nmap \
                curl \
                wget \
                git \
                traceroute \
                nc \
                bind-utils \
                net-tools
            ;;
        arch|manjaro)
            sudo pacman -S --noconfirm \
                python-pip \
                base-devel \
                openssl \
                libffi \
                libpcap \
                nmap \
                curl \
                wget \
                git \
                traceroute \
                gnu-netcat \
                bind-tools \
                net-tools
            ;;
        macos)
            if command -v brew &> /dev/null; then
                brew install \
                    python3 \
                    openssl \
                    libpcap \
                    nmap \
                    curl \
                    wget \
                    git \
                    traceroute \
                    netcat \
                    bind
            else
                log_warning "Homebrew not found. Please install dependencies manually."
            fi
            ;;
        *)
            log_warning "Unknown OS. Skipping system dependencies."
            log_info "Please install: python3-pip, python3-venv, build-essential, libssl-dev, libffi-dev, libpcap-dev, nmap"
            ;;
    esac
    
    log_success "System dependencies installed"
}

create_venv() {
    log_info "Creating virtual environment..."
    
    if [[ -d "$VENV_DIR" ]]; then
        log_warning "Virtual environment already exists, recreating..."
        rm -rf "$VENV_DIR"
    fi
    
    python3 -m venv "$VENV_DIR"
    log_success "Virtual environment created at $VENV_DIR"
}

activate_venv() {
    log_info "Activating virtual environment..."
    source "$VENV_DIR/bin/activate"
    log_success "Virtual environment activated"
}

install_python_deps() {
    log_info "Installing Python dependencies..."
    
    pip install --upgrade pip setuptools wheel
    
    if [[ -f "$SCRIPT_DIR/requirements.txt" ]]; then
        pip install -r "$SCRIPT_DIR/requirements.txt"
    else
        log_warning "requirements.txt not found, installing core packages..."
        pip install \
            requests \
            flask \
            flask-cors \
            jinja2 \
            werkzeug \
            paramiko \
            cryptography \
            psutil \
            pyyaml \
            python-dotenv
    fi
    
    log_success "Python dependencies installed"
}

create_directories() {
    log_info "Creating application directories..."
    
    mkdir -p "$SCRIPT_DIR"/.war_grizzly_v1/{phishing_pages,captured_credentials,ssh_keys,traffic_logs,temp,web_templates,sessions,threat_logs,network_maps,reports}
    mkdir -p "$SCRIPT_DIR"/war_grizzly_reports/scans
    
    log_success "Directories created"
}

create_config() {
    log_info "Creating default configuration..."
    
    if [[ ! -f "$SCRIPT_DIR/.env" ]]; then
        cat > "$SCRIPT_DIR/.env" << EOF
# WAR-GRIZZLY-V1 Configuration
VERSION=1.0.0
DEBUG=false
LOG_LEVEL=INFO

# Database
DATABASE_PATH=.war_grizzly_v1/war_grizzly_v1.db

# Web Server
WEB_HOST=127.0.0.1
WEB_PORT=8080

# Phishing Server
PHISHING_HOST=0.0.0.0
PHISHING_PORT=8080

# SSH
SSH_TIMEOUT=30
SSH_MAX_CONNECTIONS=10

# Scanning
SCAN_TIMEOUT=300
MAX_THREADS=100

# Traffic Generation
MAX_PACKETS=10000
MAX_DURATION=60
EOF
        log_success "Configuration created at .env"
    else
        log_warning "Configuration already exists, skipping"
    fi
}

run_check() {
    log_info "Running requirements check..."
    
    if [[ -f "$SCRIPT_DIR/requirements-check.py" ]]; then
        python "$SCRIPT_DIR/requirements-check.py"
    else
        log_warning "requirements-check.py not found, skipping"
    fi
}

show_completion() {
    echo ""
    echo -e "${GREEN}╔══════════════════════════════════════════════════════════════╗"
    echo -e "║     Installation Complete!                                   ║"
    echo -e "╚══════════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${BOLD}To use WAR-GRIZZLY-V1:${NC}"
    echo ""
    echo -e "  1. Activate the virtual environment:"
    echo -e "     ${CYAN}source $VENV_DIR/bin/activate${NC}"
    echo ""
    echo -e "  2. Run the application:"
    echo -e "     ${CYAN}python war_grizzly_v1.py${NC}"
    echo ""
    echo -e "  3. Or run the check script:"
    echo -e "     ${CYAN}python requirements-check.py${NC}"
    echo ""
    echo -e "${YELLOW}⚠️  FOR AUTHORIZED SECURITY TESTING ONLY${NC}"
    echo ""
}

# Main installation flow
main() {
    print_banner
    check_root
    check_os
    check_python
    install_system_deps
    create_venv
    activate_venv
    install_python_deps
    create_directories
    create_config
    run_check
    show_completion
}

# Run main
main "$@"
