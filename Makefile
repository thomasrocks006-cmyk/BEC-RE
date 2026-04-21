.PHONY: help test arch stage-test walkthrough full-check lint type-check typecheck coverage install dev-install clean security contamination gate

# Default target
help:
	@echo "BEC-RE Development Makefile"
	@echo ""
	@echo "Per-Prompt Testing Loop Commands:"
	@echo "  test           - Run fast unit + integration tests"
	@echo "  arch           - Check architecture boundaries and stage violations"
	@echo "  stage-test     - Run stage-specific gate tests"
	@echo "  walkthrough    - Execute functional walkthrough validation"
	@echo "  contamination  - Run architecture contamination probes"
	@echo "  full-check     - Run complete validation suite (test + arch + stage + contamination + walkthrough)"
	@echo "  gate           - Run full promotion gate validation"
	@echo ""
	@echo "Quality Gates:"
	@echo "  lint           - Run ruff linter and formatter check"
	@echo "  typecheck      - Run mypy type checking"
	@echo "  type-check     - Run mypy type checking"
	@echo "  coverage       - Run tests with branch coverage report"
	@echo "  security       - Run pip-audit and detect-secrets"
	@echo ""
	@echo "Setup:"
	@echo "  install        - Install project dependencies"
	@echo "  dev-install    - Install project + dev dependencies"
	@echo "  setup          - Full setup (dev-install + pre-commit + baseline)"
	@echo ""
	@echo "Utilities:"
	@echo "  clean          - Remove cache, coverage, and build artifacts"
	@echo ""

# ============================================================================
# PER-PROMPT TESTING LOOP (THE CRITICAL WORKFLOW)
# ============================================================================

# 1. LOCAL TEST (fast feedback)
test:
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "🧪 Running Unit + Integration Tests (fast)"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	pytest -m "unit or integration" -q --tb=short --no-header --no-summary || ([ $$? -eq 5 ] && echo "⚠️  No tests found" && exit 1)

# 2. STRUCTURAL CHECK (anti-drift mechanism)
arch:
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "🏛️  Checking Architecture Boundaries"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	python scripts/architecture_check.py

# 3. STAGE TEST (promotion readiness)
stage-test:
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "🚦 Running Stage Gate Tests"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	pytest -m stage_gate -q --tb=short --no-header || ([ $$? -eq 5 ] && echo "✅ No stage gate tests yet (OK for initial setup)" && exit 0)

# 4. CONTAMINATION PROBES (architecture drift detection)
contamination:
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "🔬 Running Contamination Probes"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	pytest -m contamination -q --tb=short --no-header || ([ $$? -eq 5 ] && echo "✅ No contamination probes yet (OK for initial setup)" && exit 0)

# 5. FUNCTIONAL WALKTHROUGH (behavior validation)
walkthrough:
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "🚶 Running Functional Walkthrough"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	python scripts/run_walkthrough.py

# 6. FULL LOCAL GATE (complete validation before commit)
full-check: test arch stage-test contamination walkthrough
	@echo ""
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
	@echo "✅ Full check complete"
	@echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Full promotion gate validation
gate: lint typecheck test arch stage-test contamination walkthrough security
	@echo ""
	@echo "✅ Stage gate validation complete"

# ============================================================================
# QUALITY GATES
# ============================================================================

lint:
	@echo "🔍 Running ruff linter..."
	ruff check src tests
	@echo "✨ Running ruff formatter check..."
	ruff format --check src tests

lint-fix:
	@echo "🔧 Running ruff linter with auto-fix..."
	ruff check --fix src tests
	@echo "✨ Running ruff formatter..."
	ruff format src tests

type-check:
	@echo "🔬 Running mypy type checker..."
	mypy src tests

typecheck: type-check

coverage:
	@echo "📊 Running tests with branch coverage..."
	pytest --cov=src --cov-report=term-missing --cov-report=html --cov-branch
	@echo ""
	@echo "HTML coverage report: htmlcov/index.html"

security:
	@echo "🔒 Running pip-audit for dependency vulnerabilities..."
	pip-audit
	@echo ""
	@echo "🔐 Scanning for secrets..."
	detect-secrets scan --baseline .secrets.baseline

# ============================================================================
# SETUP COMMANDS
# ============================================================================

install:
	pip install -e .

dev-install:
	pip install -e ".[dev]"

setup: dev-install
	@echo "🔧 Setting up pre-commit hooks..."
	pre-commit install
	@echo "🔐 Creating detect-secrets baseline..."
	detect-secrets scan > .secrets.baseline || true
	@echo ""
	@echo "✅ Development environment ready!"
	@echo ""
	@echo "Next steps:"
	@echo "  1. Review .secrets.baseline if needed"
	@echo "  2. Run 'make test' to verify setup"
	@echo "  3. Run 'make full-check' before commits"

# ============================================================================
# UTILITIES
# ============================================================================

clean:
	@echo "🧹 Cleaning up..."
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf .mypy_cache
	rm -rf .ruff_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf dist
	rm -rf build
	rm -rf *.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	@echo "✨ Clean!"

# ============================================================================
# TEST VARIANTS (for different scenarios)
# ============================================================================

test-all:
	@echo "🧪 Running ALL tests (including slow)..."
	pytest

test-unit:
	@echo "🧪 Running unit tests only..."
	pytest -m unit

test-integration:
	@echo "🧪 Running integration tests only..."
	pytest -m integration

test-parallel:
	@echo "🧪 Running tests in parallel..."
	pytest -n auto -m "unit or integration"

test-verbose:
	@echo "🧪 Running tests with verbose output..."
	pytest -v -m "unit or integration"

test-stage:
	@echo "🧪 Running all stage tests..."
	pytest -m "s1 or s2 or s3 or s4 or s5 or s6"
