#!/usr/bin/env python3
"""
WAR-GRIZZLY-V1 - Setup Configuration
Author: Ian Carter Kulani
Version: 1.0.0
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    with open(requirements_file, "r") as f:
        requirements = [
            line.strip() 
            for line in f 
            if line.strip() and not line.startswith("#")
        ]

setup(
    name="war-grizzly-v1",
    version="1.0.0",
    author="Ian Carter Kulani",
    author_email="security@example.com",
    description="WAR-GRIZZLY-V1 - Cyber Command Platform",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/example/war-grizzly-v1",
    license="MIT",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Information Technology",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Security",
        "Topic :: System :: Networking",
    ],
    keywords="security, penetration-testing, network-scanning, threat-detection",
    python_requires=">=3.8",
    py_modules=["war_grizzly_v1"],
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "war-grizzly=war_grizzly_v1:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
