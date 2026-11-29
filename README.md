# Crivo

**Build. Audit. Secure.**

**Evidence-driven AppSec reviews for AI-assisted software development.**

Agent Skill · 153 baseline controls · 17 domains · Offline HTML dashboard · MIT

Crivo guides an AI coding agent through an authorized pre-deployment audit of web apps, APIs and SaaS projects. It adapts to the stack, tracks evidence and produces a reproducible release recommendation. It includes business logic and subscription abuse checks alongside conventional web security. The agent executes the audit with its available tools; the bundled Python program only validates and renders results. It is not a standalone pentesting engine or security certification.

[Example dashboard (synthetic)](examples/dashboard.html) · [Skill instructions](SKILL.md) · [Changelog](CHANGELOG.md) · [Português](README.pt-BR.md)

## What it does

- Maps architecture, trust boundaries, endpoints, roles and sensitive flows.
- Guides SAST, SCA, secret scanning, controlled runtime tests and manual review, where available and authorized.
- Covers billing, trial eligibility, paid entitlements, quotas, tenant isolation, cloud, CI/CD, AI and route optimization.
- Distinguishes verified passes, confirmed failures, blocked, untested and inapplicable checks.
- Computes coverage, verified pass rate and readiness independently of the agent; blocks GO for mandatory failures, critical/high findings or incomplete applicable tests.
- Generates a responsive offline HTML report with domain bars, severity chart, remediation priorities and expandable evidence inventory. No external JavaScript, network calls or dependencies beyond Python 3.9+.

## Install

### Interactive terminal installation

Clone this repository or extract the release package, then run the installer from your target project:

```sh
git clone https://github.com/DylanBorges/Crivo.git
python3 Crivo/install.py
```

Or run it from an extracted local folder:

```sh
python3 /path/to/crivo/install.py
```

Select agents, project/global scope, review destinations and confirm. The offline installer does not overwrite existing installations, install scanners or use the network. For another agent, choose a custom skills directory. On Windows use `py -3` or `python` instead of `python3` if needed.

### Via Vercel Skills CLI

With Node.js and the [Vercel Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add DylanBorges/Crivo --skill crivo
```

Or from a local folder:

```sh
npx skills add /path/to/crivo
```

Omit `-y` to retain interactive selection. The external CLI may use the network and write its own metadata. Review its package/version before running.

### Manual installation

Copy the skill payload (`SKILL.md`, `LICENSE`, `references/`, and `scripts/`) into a `crivo/` folder inside a skill directory supported by your agent. For example, project-level `.agents/skills/crivo/` for Codex or `.claude/skills/crivo/` for Claude Code; check your client's current documentation. Other clients may require a different location or manual skill registration. Keep the folder name unchanged. Generic agents without native skill support can read `SKILL.md` and its relative references manually, subject to their filesystem/shell capabilities.

This follows the open [Agent Skills specification](https://agentskills.io/specification). Compatibility with every client is not guaranteed or tested. No scanner is installed automatically. Only run on owned or explicitly authorized systems; default is read-only local review.

### Upgrading and migrating

To update, back up or move the previous skill folder first, then rerun the installer. If you previously installed the skill under its old name, move that folder out of the active skills directory after backing it up to avoid duplicate skills. Crivo does not remove existing installations automatically.

## Use

Ask the agent:

> Use Crivo to audit this repository before deployment. Start with read-only review. Identify architecture and applicable controls, use existing authorized test tools, and report evidence and missing coverage. Do not change code or deploy. Generate the JSON and HTML reports in a private directory. Dynamic tests are limited to the authorized sandbox after scope is established.

To preview the synthetic report, from the skill root:

```sh
python3 scripts/render_report.py examples/report.json examples/dashboard.html
python3 -m unittest discover -s tests -v
```

Open `examples/dashboard.html` in a browser. In GitHub's source view the HTML may not render; download it or open locally. Never reuse demo results as audit evidence.

For actual audit results:

```sh
python3 scripts/render_report.py /path/to/private/results.json /path/to/private/dashboard.html
```

## Mandatory approval before remediation

Audit first, then present numbered `FIX-xxx` proposals with affected files, risks, validation and rollback. Stop and wait for explicit approval of the current plan or selected IDs. Never silently edit the project, install tools, migrate data, commit, push or deploy. See [approval protocol](references/approval.md). This is an agent instruction, not a technical sandbox; configure the host agent to require write/command approval as well.

## Scoring

Readiness = passed/applicable. Coverage = executed/applicable. Verified pass rate = passed/executed. Equal-weight controls are a transparent heuristic, not CVSS, a compliance percentage or security probability. NO-GO for confirmed critical/high findings or any mandatory failure; INCOMPLETE when applicable controls are unverified; GO only for the declared scope when gate criteria are met. Review lower nonmandatory findings and scope limitations before any real release.

## Structure

```text
Crivo/
  SKILL.md
  install.py
  README.md
  README.pt-BR.md
  CHANGELOG.md
  LICENSE
  .gitignore
  .gitattributes
  .github/
    workflows/ci.yml
  references/
    approval.md
    business-logic.md
    catalog.json
    execution.md
    report-format.md
  scripts/
    render_report.py
  examples/
    report.json
    dashboard.html
  tests/
    test_install.py
    test_report.py
```

## Standards and limitations

Inspired by [OWASP ASVS 5.0](https://asvs.owasp.org/), [WSTG](https://owasp.org/www-project-web-security-testing-guide/), [API Security Top 10](https://api-security.owasp.org/), [GenAI Security](https://genai.owasp.org/) and [NIST SSDF](https://csrc.nist.gov/projects/ssdf). The catalog is original and not an exhaustive ASVS mapping. The renderer validates the structure, not the truth of submitted evidence. Human review, valid applicability decisions, real tests and deployment-specific verification remain necessary.

## Contributing

Propose new controls with stable IDs, expected security property and evidence requirements. Add regression tests for renderer changes; use synthetic fixtures only. Never include live secrets, personal information, private vulnerabilities or customer routes in pull requests. Report security defects privately to the repository maintainer rather than publishing sensitive evidence.

MIT. See [LICENSE](LICENSE).
