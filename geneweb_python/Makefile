# Makefile for Geneweb Python TDD Development

.PHONY: help install test test-unit test-integration test-e2e test-fast test-full lint format type-check coverage clean dev-setup

help:		## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

dev-setup:	## Setup development environment
	pip install -e ".[dev]"
	pre-commit install

install:	## Install package in development mode
	pip install -e .

test:		## Run all tests
	pytest

test-fast:	## Run tests excluding slow E2E tests
	pytest -m "not e2e and not slow"

test-full:	## Run all tests including E2E
	pytest -m "unit or integration or e2e"

test-unit:	## Run unit tests only
	pytest -m unit

test-integration:	## Run integration tests only
	pytest -m integration

test-e2e:	## Run end-to-end tests only
	pytest -m e2e

test-tdd:	## Run TDD cycle tests
	pytest -m tdd

test-watch:	## Run tests in watch mode
	pytest-watch

coverage:	## Generate coverage report
	pytest --cov=src --cov-report=html --cov-report=term

lint:		## Run linting
	flake8 src tests --max-line-length=88

format:		## Format code
	black src tests
	isort src tests

type-check:	## Run type checking
	mypy src

quality:	## Run all quality checks
	$(MAKE) format lint type-check

ci-test:	## Run tests for CI environment
	pytest --cov=src --cov-report=xml --cov-report=term-missing

ci-quality:	## Run quality checks for CI
	flake8 src tests --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 src tests --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
	black --check src tests
	isort --check-only src tests
	mypy src || true

clean:		## Clean up build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -delete
	find . -type f -name "*.pyc" -delete

# TDD Development Cycle
tdd-red:	## TDD: Write failing test
	@echo "🔴 RED: Write a failing test"
	pytest --tb=short || true

tdd-green:	## TDD: Make test pass
	@echo "🟢 GREEN: Make the test pass"
	pytest --tb=short

tdd-refactor:	## TDD: Refactor code
	@echo "🔵 REFACTOR: Improve code quality"
	$(MAKE) quality
	pytest

# Development workflow
dev-cycle:	## Complete development cycle
	$(MAKE) tdd-red
	$(MAKE) tdd-green
	$(MAKE) tdd-refactor
