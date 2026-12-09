# WAR-GRIZZLY-V1 - PowerShell Installation Script
# Author: Ian Carter Kulani
# Version: 1.0.0

#Requires -Version 5.1

param(
    [switch]$Force,
    [switch]$SkipSystemDeps
)

$ErrorActionPreference = "Stop"

# Colors
function Write-Info { param($Message) Write-Host "[INFO] $Message" -ForegroundColor Cyan }
function Write-Success { param($Message) Write-Host "[✓] $Message" -ForegroundColor Green }
function Write-Warning { param($Message) Write-Host "[!] $Message" -ForegroundColor Yellow }
function Write-Error { param($Message) Write-Host "[✗] $Message" -ForegroundColor Red }

# Banner
Write-Host @"
╔══════════════════════════════════════════════════════════════╗
║     WAR-GRIZZLY-V1 - Installation Script                     ║
║     Author: Ian Carter Kulani                                ║
╚══════════════════════════════════════════════════════════════╝
"@ -ForegroundColor Cyan

# Script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

# Check Python
Write-Info "Checking Python installation..."
try {
    $pythonVersion = python --version 2>&1
    Write-Success "Python $pythonVersion found"
} catch {
    Write-Error "Python not found. Please install Python 3.8+ from https://python.org"
    exit 1
}

# Check pip
Write-Info "Checking pip..."
try {
    python -m pip --version | Out-Null
    Write-Success "pip found"
} catch {
    Write-Warning "pip not found. Installing..."
    python -m ensurepip --upgrade
}

# Check for system dependencies (Windows)
if (-not $SkipSystemDeps) {
    Write-Info "Checking system dependencies..."
    
    # Check for nmap
    if (-not (Get-Command nmap -ErrorAction SilentlyContinue)) {
        Write-Warning "nmap not found. Install from https://nmap.org/download.html"
    } else {
        Write-Success "nmap found"
    }
    
    # Check for curl (usually built-in on Windows 10+)
    if (Get-Command curl -ErrorAction SilentlyContinue) {
        Write-Success "curl found"
    } else {
        Write-Warning "curl not found"
    }
    
    # Check for ssh (usually built-in on Windows 10+)
    if (Get-Command ssh -ErrorAction SilentlyContinue) {
        Write-Success "ssh found"
    } else {
        Write-Warning "ssh not found. Enable OpenSSH in Windows Features"
    }
}

# Create virtual environment
Write-Info "Creating virtual environment..."
$VenvDir = Join-Path $ScriptDir "venv"

if (Test-Path $VenvDir) {
    if ($Force) {
        Write-Warning "Removing existing virtual environment..."
        Remove-Item -Recurse -Force $VenvDir
    } else {
        Write-Warning "Virtual environment exists. Use -Force to recreate."
    }
}

if (-not (Test-Path $VenvDir)) {
    python -m venv $VenvDir
    Write-Success "Virtual environment created"
}

# Activate virtual environment
Write-Info "Activating virtual environment..."
$ActivateScript = Join-Path $VenvDir "Scripts\Activate.ps1"
if (Test-Path $ActivateScript) {
    & $ActivateScript
    Write-Success "Virtual environment activated"
}

# Upgrade pip
Write-Info "Upgrading pip..."
python -m pip install --upgrade pip setuptools wheel

# Install dependencies
Write-Info "Installing Python dependencies..."
$RequirementsFile = Join-Path $ScriptDir "requirements.txt"

if (Test-Path $RequirementsFile) {
    pip install -r $RequirementsFile
    Write-Success "Dependencies installed from requirements.txt"
} else {
    Write-Warning "requirements.txt not found, installing core packages..."
    pip install requests flask flask-cors jinja2 werkzeug paramiko cryptography psutil pyyaml python-dotenv
    Write-Success "Core dependencies installed"
}

# Create directories
Write-Info "Creating application directories..."
$Directories = @(
    ".war_grizzly_v1",
    ".war_grizzly_v1\phishing_pages",
    ".war_grizzly_v1\captured_credentials",
    ".war_grizzly_v1\ssh_keys",
    ".war_grizzly_v1\traffic_logs",
    ".war_grizzly_v1\temp",
    ".war_grizzly_v1\web_templates",
    ".war_grizzly_v1\sessions",
    ".war_grizzly_v1\threat_logs",
    ".war_grizzly_v1\network_maps",
    ".war_grizzly_v1\reports",
    "war_grizzly_reports",
    "war_grizzly_reports\scans"
)

foreach ($dir in $Directories) {
    $fullPath = Join-Path $ScriptDir $dir
    if (-not (Test-Path $fullPath)) {
        New-Item -ItemType Directory -Path $fullPath -Force | Out-Null
    }
}
Write-Success "Directories created"

# Create config
Write-Info "Creating default configuration..."
$ConfigFile = Join-Path $ScriptDir ".env"
if (-not (Test-Path $ConfigFile)) {
    @"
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
"@ | Out-File -FilePath $ConfigFile -Encoding UTF8
    Write-Success "Configuration created at .env"
}

# Run requirements check
Write-Info "Running requirements check..."
$CheckScript = Join-Path $ScriptDir "requirements-check.py"
if (Test-Path $CheckScript) {
    python $CheckScript
}

# Completion
Write-Host @"

╔══════════════════════════════════════════════════════════════╗
║     Installation Complete!                                   ║
╚══════════════════════════════════════════════════════════════╝

To use WAR-GRIZZLY-V1:

  1. Activate virtual environment:
     .\venv\Scripts\Activate.ps1

  2. Run the application:
     python war_grizzly_v1.py

  3. Or run the check script:
     python requirements-check.py

⚠️  FOR AUTHORIZED SECURITY TESTING ONLY

"@ -ForegroundColor Green
