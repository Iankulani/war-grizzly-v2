#!/usr/bin/env python3
"""
WAR-GRIZZLY-V1 - Requirements Checker
Author: Ian Carter Kulani
Version: 1.0.0
"""

import subprocess
import sys
import importlib
from pathlib import Path

# Colors
class C:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

# Required packages mapping: import_name -> pip_name
REQUIRED_PACKAGES = {
    # Core
    'requests': 'requests',
    'urllib3': 'urllib3',
    'certifi': 'certifi',
    
    # Web Framework
    'flask': 'Flask',
    'flask_socketio': 'Flask-SocketIO',
    'flask_cors': 'Flask-CORS',
    'jinja2': 'Jinja2',
    'werkzeug': 'Werkzeug',
    
    # Networking
    'paramiko': 'paramiko',
    'scapy': 'scapy',
    'dns': 'dnspython',
    'whois': 'whois',
    'netaddr': 'netaddr',
    'cryptography': 'cryptography',
    
    # System
    'psutil': 'psutil',
    'yaml': 'pyyaml',
    'dotenv': 'python-dotenv',
    
    # Data Processing
    'pandas': 'pandas',
    'numpy': 'numpy',
    
    # Visualization
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    
    # PDF
    'reportlab': 'reportlab',
    
    # Web Scraping
    'bs4': 'beautifulsoup4',
    'lxml': 'lxml',
    
    # QR Code
    'qrcode': 'qrcode',
    'PIL': 'pillow',
    
    # URL Shortening
    'pyshorteners': 'pyshorteners',
    
    # Bot Integration
    'discord': 'discord.py',
    'telethon': 'telethon',
    'slack_sdk': 'slack-sdk',
    
    # Google
    'google.oauth2': 'google-auth',
    'googleapiclient': 'google-api-python-client',
    
    # Selenium
    'selenium': 'selenium',
    'webdriver_manager': 'webdriver-manager',
    
    # Database
    'sqlalchemy': 'sqlalchemy',
    
    # Logging
    'colorlog': 'colorlog',
}

OPTIONAL_PACKAGES = {
    'discord': 'discord.py',
    'telethon': 'telethon',
    'slack_sdk': 'slack-sdk',
    'selenium': 'selenium',
    'webdriver_manager': 'webdriver-manager',
    'google.oauth2': 'google-auth',
    'googleapiclient': 'google-api-python-client',
    'pyshorteners': 'pyshorteners',
    'qrcode': 'qrcode',
    'PIL': 'pillow',
}


def check_package(import_name: str) -> tuple:
    """Check if a package is installed"""
    try:
        module = importlib.import_module(import_name)
        version = getattr(module, '__version__', 'unknown')
        return True, version
    except ImportError:
        return False, None
    except Exception:
        return True, 'unknown'


def check_python_version():
    """Check Python version"""
    major, minor = sys.version_info[:2]
    if major >= 3 and minor >= 8:
        return True, f"{major}.{minor}"
    return False, f"{major}.{minor}"


def check_system_tools():
    """Check for required system tools"""
    tools = {
        'nmap': 'Network scanning',
        'ping': 'Network testing',
        'traceroute': 'Network path analysis',
        'curl': 'HTTP requests',
        'netcat': 'Network connections',
        'ssh': 'SSH connections',
        'git': 'Version control',
        'docker': 'Containerization',
    }
    
    results = {}
    for tool, desc in tools.items():
        try:
            result = subprocess.run(
                ['which', tool],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                results[tool] = (True, result.stdout.strip())
            else:
                results[tool] = (False, None)
        except Exception:
            results[tool] = (False, None)
    
    return results


def install_missing_packages(packages: list):
    """Install missing packages"""
    if not packages:
        return True
    
    print(f"\n{C.CYAN}Installing missing packages...{C.RESET}")
    pip_packages = [REQUIRED_PACKAGES.get(p, p) for p in packages]
    
    try:
        subprocess.check_call(
            [sys.executable, '-m', 'pip', 'install', '--upgrade'] + pip_packages
        )
        return True
    except subprocess.CalledProcessError as e:
        print(f"{C.RED}Failed to install packages: {e}{C.RESET}")
        return False


def main():
    """Main check function"""
    print(f"""
{C.CYAN}╔══════════════════════════════════════════════════════════════╗
║     WAR-GRIZZLY-V1 - Requirements Checker                    ║
║     Author: Ian Carter Kulani                                ║
╚══════════════════════════════════════════════════════════════╝{C.RESET}
""")
    
    # Check Python version
    print(f"{C.BOLD}[1] Python Version Check{C.RESET}")
    py_ok, py_ver = check_python_version()
    if py_ok:
        print(f"  {C.GREEN}✓ Python {py_ver} (OK){C.RESET}")
    else:
        print(f"  {C.RED}✗ Python {py_ver} (Requires 3.8+){C.RESET}")
    
    # Check required packages
    print(f"\n{C.BOLD}[2] Required Packages{C.RESET}")
    missing = []
    installed = 0
    
    for import_name, pip_name in REQUIRED_PACKAGES.items():
        is_optional = import_name in OPTIONAL_PACKAGES
        ok, version = check_package(import_name)
        
        if ok:
            print(f"  {C.GREEN}✓{C.RESET} {pip_name:<30} {version}")
            installed += 1
        else:
            if is_optional:
                print(f"  {C.YELLOW}○{C.RESET} {pip_name:<30} (optional)")
            else:
                print(f"  {C.RED}✗{C.RESET} {pip_name:<30} (MISSING)")
                missing.append(import_name)
    
    # Check system tools
    print(f"\n{C.BOLD}[3] System Tools{C.RESET}")
    tools = check_system_tools()
    for tool, (ok, path) in tools.items():
        if ok:
            print(f"  {C.GREEN}✓{C.RESET} {tool:<20} {path}")
        else:
            print(f"  {C.YELLOW}○{C.RESET} {tool:<20} (not found)")
    
    # Summary
    print(f"\n{C.BOLD}[4] Summary{C.RESET}")
    total = len(REQUIRED_PACKAGES)
    print(f"  Packages installed: {C.GREEN}{installed}/{total}{C.RESET}")
    
    if missing:
        print(f"  Missing required: {C.RED}{len(missing)}{C.RESET}")
        print(f"\n  Missing packages: {', '.join(missing)}")
        
        # Ask to install
        try:
            response = input(f"\n{C.YELLOW}Install missing packages? [y/N]: {C.RESET}").strip().lower()
            if response in ('y', 'yes'):
                if install_missing_packages(missing):
                    print(f"{C.GREEN}✓ Packages installed successfully{C.RESET}")
                else:
                    print(f"{C.RED}✗ Failed to install packages{C.RESET}")
                    return 1
        except (KeyboardInterrupt, EOFError):
            print(f"\n{C.YELLOW}Cancelled{C.RESET}")
    else:
        print(f"  {C.GREEN}✓ All required packages installed{C.RESET}")
    
    # Final status
    if missing and not install_missing_packages([]):
        print(f"\n{C.RED}✗ Some requirements are missing{C.RESET}")
        return 1
    else:
        print(f"\n{C.GREEN}✓ WAR-GRIZZLY-V1 is ready to run{C.RESET}")
        return 0


if __name__ == "__main__":
    sys.exit(main())
