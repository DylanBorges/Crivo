# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.1] - 2026-11-29

### Added

- 153 baseline security controls across 17 domains in `references/catalog.json`, including SaaS business logic, billing and trial abuse, AI/agents, and route optimization.
- Mandatory human approval gate protocol (`references/approval.md`) requiring numbered `FIX-xxx` remediation proposals before any repository or environment changes.
- Offline, Python standard-library report validator and HTML dashboard renderer (`scripts/render_report.py`) with independent `GO` / `NO-GO` / `INCOMPLETE` gate evaluation.
- Interactive offline installer (`install.py`) supporting Antigravity, Codex, Claude Code, Gemini CLI, and custom skills directories without overwriting existing installations.
- Synthetic demo audit dataset and rendered HTML dashboard (`examples/report.json`, `examples/dashboard.html`).
- Unit test suite (`tests/test_report.py`, `tests/test_install.py`) and GitHub Actions CI workflow (`.github/workflows/ci.yml`).
