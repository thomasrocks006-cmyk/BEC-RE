# BEC-RE: Real Estate Simulation System

A staged, disciplined, architecture-enforced simulation system built with test-driven development and quality gates from day one.

## 🎯 Core Philosophy

- **Staged Development**: Build piece by piece (S1 → S2 → S3 → S4 → S5 → S6)
- **Architecture Enforcement**: Hard boundaries prevent drift
- **Quality Gates**: Can't proceed without passing all checks
- **Behavior Testing**: We test what the system *does*, not just what the code says
- **Per-Prompt Discipline**: Every change validated immediately

## 📋 Master Documents

- **BEC_Master_Build_Plan.docx**: Exact build specifications and stage definitions
- **BEC ROADMAP FINAL.docx**: Project roadmap and north star guidance
- **WORKFLOW.md**: Per-prompt testing workflow (read before every prompt!)

## 🚀 Quick Start

### First Time Setup
```bash
make setup
```

This installs all dependencies, configures pre-commit hooks, and initializes security baselines.

### Per-Prompt Workflow
```bash
make test          # Fast unit + integration tests
make arch          # Architecture boundary check
make stage-test    # Stage gate validation
make walkthrough   # Functional behavior check
make full-check    # All of the above
```

**See [WORKFLOW.md](WORKFLOW.md) for detailed per-prompt instructions.**

## 🧪 Testing Stack (Day-One Core)

### Testing Framework
- **pytest**: Core test runner
- **pytest-cov**: Coverage with branch analysis
- **pytest-xdist**: Parallel test execution
- **hypothesis**: Property-based testing
- **freezegun**: Time-based test control
- **coverage[toml]**: Branch coverage analysis
- **pytest-randomly**: Test order randomization (exposes hidden coupling)

### Quality Gates
- **ruff**: Fast Python linter + formatter (replaces flake8, isort, black)
- **mypy**: Strict type checking
- **pre-commit**: Git hooks for quality enforcement

### Repo Hygiene & Security
- **pip-audit**: Scan dependencies for vulnerabilities
- **detect-secrets**: Prevent secret leakage

## 🏗️ Project Structure

```
BEC-RE/
├── src/                    # Source code (staged architecture)
│   ├── core/              # Stage 1: Core primitives
│   ├── simulation/        # Stage 2: Simulation engine
│   ├── market/            # Stage 3: Market mechanics
│   ├── agent/             # Stage 4: Agent behavior
│   ├── decision/          # Stage 5: Decision logic
│   └── integration/       # Stage 6: Integration layer
├── tests/                 # Test suite
│   ├── unit/             # Fast, isolated tests
│   ├── integration/      # Multi-component tests
│   └── stage_gates/      # Stage promotion tests
├── scripts/               # Automation scripts
│   ├── architecture_check.py   # Enforce layer boundaries
│   └── run_walkthrough.py      # Functional validation
├── pyproject.toml         # Project config + dependencies
├── Makefile              # Per-prompt testing loop
├── WORKFLOW.md           # Mandatory per-prompt workflow
└── .pre-commit-config.yaml    # Pre-commit hooks

```

## 🛡️ Architecture Enforcement

The `architecture_check.py` script enforces:
- **Stage Boundaries**: Lower stages cannot import from higher stages
- **Layer Isolation**: Forbidden cross-layer dependencies
- **Import Rules**: Only allowed dependencies per layer

This is the **anti-drift mechanism** that prevents agent hallucination.

## 📊 Testing Layers

| Layer | Tool | Purpose |
|-------|------|---------|
| Code correctness | pytest | Unit + integration tests |
| Logic edge cases | hypothesis | Property-based testing |
| Structure enforcement | architecture_check.py | Boundary validation |
| Stage validity | stage gate tests | Promotion readiness |
| Behavior | walkthrough | End-to-end validation |
| Promotion | CI + stage gates | Deployment readiness |

## 🔒 Security & Quality

- **pip-audit**: Runs in CI to catch vulnerable dependencies
- **detect-secrets**: Scans for accidentally committed secrets
- **pre-commit hooks**: Enforce quality before commit
- **Branch coverage**: More meaningful than line coverage for decision-heavy logic

## 📝 Development Workflow

### Every Prompt Must:
1. **Implement** code for current stage only
2. **Test** with `make test`
3. **Check architecture** with `make arch`
4. **Validate stage** with `make stage-test`
5. **Walkthrough** with `make walkthrough`
6. **Report** results (pass/fail, issues, ready status)

### Before Every Commit:
```bash
make full-check
```

### Before Every Push:
```bash
make full-check
make security
```

## 🎓 Key Principles

### We Test Behavior, Not Just Code
- Unit tests verify **correctness**
- Integration tests verify **interaction**
- Walkthroughs verify **behavior**
- Architecture checks verify **structure**

### Stage-Based Development
Each stage builds on the previous:
- **S1**: Core primitives (no dependencies)
- **S2**: Simulation engine (depends on S1)
- **S3**: Market mechanics (depends on S1, S2)
- **S4**: Agent behavior (depends on S1-S3)
- **S5**: Decision logic (depends on S1-S4)
- **S6**: Integration layer (depends on all)

### Hard Gates, Not Soft Warnings
- Tests must pass, not just warn
- Architecture violations block progress
- No moving ahead on partial passes
- Quality is enforced, not suggested

## 🔧 Available Commands

Run `make help` to see all available commands.

## 📚 Additional Resources

- Python Testing Best Practices: pytest.org
- Coverage.py Branch Coverage: coverage.readthedocs.io
- Property-Based Testing: hypothesis.readthedocs.io

## 🤝 Contributing

1. Follow the per-prompt workflow (see WORKFLOW.md)
2. All tests must pass (`make full-check`)
3. No architecture violations (`make arch`)
4. Security scans clean (`make security`)
5. Pre-commit hooks must pass

## 📄 License

[To be determined]

---

**Remember**: Every prompt = build → test → verify → gate → report

This is how we maintain system integrity and prevent drift.
