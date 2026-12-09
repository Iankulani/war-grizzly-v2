# WAR-GRIZZLY-V1 - Makefile
# Author: Ian Carter Kulani
# Version: 1.0.0

.PHONY: all install install-dev test lint format clean build docker docker-build docker-run docker-stop check help

# Variables
PYTHON := python3
PIP := pip3
PYTEST := pytest
DOCKER := docker
DOCKER_IMAGE := war-grizzly-v1
DOCKER_TAG := latest
DOCKER_ALPINE := war-grizzly-v1-alpine
VERSION := 1.0.0

# Colors
GREEN := \033[92m
RED := \033[91m
YELLOW := \033[93m
CYAN := \033[96m
RESET := \033[0m

# Default target
all: check install

## help: Show this help message
help:
	@echo "$(CYAN)WAR-GRIZZLY-V1 - Available Commands$(RESET)"
	@echo ""
	@grep -E '^## ' $(MAKEFILE_LIST) | sed 's/## /  /'

## check: Check system requirements and dependencies
check:
	@echo "$(CYAN)Checking requirements...$(RESET)"
	@$(PYTHON) requirements-check.py

## install: Install production dependencies
install:
	@echo "$(CYAN)Installing production dependencies...$(RESET)"
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt
	@echo "$(GREEN)✓ Dependencies installed$(RESET)"

## install-dev: Install development dependencies
install-dev: install
	@echo "$(CYAN)Installing development dependencies...$(RESET)"
	$(PIP) install pytest pytest-cov pytest-asyncio flake8 black isort mypy bandit safety
	@echo "$(GREEN)✓ Development dependencies installed$(RESET)"

## test: Run tests
test:
	@echo "$(CYAN)Running tests...$(RESET)"
	$(PYTEST) tests/ -v --cov=. --cov-report=term-missing

## lint: Run linters
lint:
	@echo "$(CYAN)Running linters...$(RESET)"
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
	@echo "$(GREEN)✓ Linting complete$(RESET)"

## format: Format code
format:
	@echo "$(CYAN)Formatting code...$(RESET)"
	black . --line-length 127
	isort . --profile black
	@echo "$(GREEN)✓ Formatting complete$(RESET)"

## security: Run security checks
security:
	@echo "$(CYAN)Running security checks...$(RESET)"
	bandit -r . -x ./tests
	safety check
	@echo "$(GREEN)✓ Security checks complete$(RESET)"

## clean: Clean build artifacts
clean:
	@echo "$(CYAN)Cleaning build artifacts...$(RESET)"
	rm -rf build/ dist/ *.egg-info/ .pytest_cache/ .mypy_cache/ .coverage htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	@echo "$(GREEN)✓ Clean complete$(RESET)"

## build: Build distribution packages
build: clean
	@echo "$(CYAN)Building distribution...$(RESET)"
	$(PYTHON) -m build
	@echo "$(GREEN)✓ Build complete$(RESET)"

## docker-build: Build Docker image
docker-build:
	@echo "$(CYAN)Building Docker image...$(RESET)"
	$(DOCKER) build -t $(DOCKER_IMAGE):$(DOCKER_TAG) -f Dockerfile .
	@echo "$(GREEN)✓ Docker image built$(RESET)"

## docker-build-alpine: Build Alpine Docker image
docker-build-alpine:
	@echo "$(CYAN)Building Alpine Docker image...$(RESET)"
	$(DOCKER) build -t $(DOCKER_ALPINE):$(DOCKER_TAG) -f Dockerfile.alpine .
	@echo "$(GREEN)✓ Alpine Docker image built$(RESET)"

## docker-build-all: Build all Docker images
docker-build-all: docker-build docker-build-alpine
	@echo "$(GREEN)✓ All Docker images built$(RESET)"

## docker-run: Run Docker container
docker-run:
	@echo "$(CYAN)Running Docker container...$(RESET)"
	$(DOCKER) run -it --rm -p 8080:8080 --name war-grizzly $(DOCKER_IMAGE):$(DOCKER_TAG)

## docker-run-alpine: Run Alpine Docker container
docker-run-alpine:
	@echo "$(CYAN)Running Alpine Docker container...$(RESET)"
	$(DOCKER) run -it --rm -p 8080:8080 --name war-grizzly-alpine $(DOCKER_ALPINE):$(DOCKER_TAG)

## docker-stop: Stop Docker container
docker-stop:
	@echo "$(CYAN)Stopping Docker container...$(RESET)"
	$(DOCKER) stop war-grizzly 2>/dev/null || true
	$(DOCKER) stop war-grizzly-alpine 2>/dev/null || true
	@echo "$(GREEN)✓ Container stopped$(RESET)"

## docker-push: Push Docker image to registry
docker-push:
	@echo "$(CYAN)Pushing Docker image...$(RESET)"
	$(DOCKER) push $(DOCKER_IMAGE):$(DOCKER_TAG)
	@echo "$(GREEN)✓ Image pushed$(RESET)"

## run: Run the application
run:
	@echo "$(CYAN)Starting WAR-GRIZZLY-V1...$(RESET)"
	$(PYTHON) war_grizzly_v1.py

## version: Show version
version:
	@echo "$(CYAN)WAR-GRIZZLY-V1 v$(VERSION)$(RESET)"

## ci: Run CI pipeline locally
ci: lint test security
	@echo "$(GREEN)✓ CI pipeline complete$(RESET)"
