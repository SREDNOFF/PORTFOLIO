[![Ivan Srednev — Forward Deployed AI Engineer](assets/hero.svg)](https://github.com/SREDNOFF)

# Engineering portfolio

**Ivan Srednev · AI Solutions & Automation Architect**

A public, evidence-led record of external open-source engineering: AI observability, SDK correctness, resilient infrastructure and developer tooling.

[GitHub profile](https://github.com/SREDNOFF) · [Website](https://srednoff.agency/en/) · [ivan@srednoff.agency](mailto:ivan@srednoff.agency)

[Case index](#engineering-case-index) · [Full PR register](CONTRIBUTIONS.md) · [Verification policy](#verification-and-ai-assisted-engineering)

## Verified contribution evidence

[![Live contribution metrics](assets/evidence.svg)](CONTRIBUTIONS.md)

**22 qualifying contributions · 20 directly merged · 15 release-confirmed · 1 approved · 1 credited through maintainer PR**

Release-confirmed contributions are included in the directly merged count. Approved and credited transfers are separate categories. [Inspect every source →](CONTRIBUTIONS.md)

## Featured engineering outcomes

- **[MCP telemetry](cases/mcp-telemetry.md)** — Prevent asynchronous capture loss in short-lived runtimes and derive useful telemetry without requiring raw tool-response capture.
- **[Cross-SDK correctness](cases/flag-evaluation.md)** — Align local flag evaluation with the server across five language ecosystems.
- **[Resilient infrastructure](cases/filebeat-resilience.md)** — Introduce bounded retry scheduling and panic recovery in legacy identity synchronization.
- **[Distributed-system reliability](cases/esdiag-backpressure.md)** — Retry rejected Elasticsearch bulk items without resending successful documents.

## Engineering case index

| Priority | Case | Stack | PRs |
|---:|---|---|---:|
| 1 | [Cross-SDK feature flag correctness](cases/flag-evaluation.md) — PostHog | TypeScript, Python, Go, Rust, Kotlin | 10 |
| 2 | [Filebeat entity analytics resilience](cases/filebeat-resilience.md) — Elastic | Go, concurrency, observability | 1 |
| 3 | [MCP SDK telemetry and lifecycle](cases/mcp-telemetry.md) — PostHog | TypeScript, Node.js, MCP | 2 |
| 4 | [Elasticsearch bulk export backpressure](cases/esdiag-backpressure.md) — Elastic | Rust, HTTP, distributed systems | 1 |
| 5 | [CoW SDK rate-limit handling](cases/cow-rate-limits.md) — CoW Protocol | TypeScript, HTTP APIs | 1 |
| 6 | [Release commit attribution](cases/sentry-release-commits.md) — Sentry | TypeScript, Git CLI | 1 |
| 7 | [Reproducible Elastic package tests](cases/elastic-package-testing.md) — Elastic | Go, Docker | 2 |
| 8 | [Browser error-handler interoperability](cases/browser-error-handlers.md) — PostHog | TypeScript, Browser SDK | 1 |
| 9 | [Windows Perfmon instance accounting](cases/perfmon.md) — Elastic | Go, Windows PDH | 1 |
| 10 | [Accessible survey controls](cases/survey-accessibility.md) — PostHog | TypeScript, React, accessibility | 1 |
| 11 | [Toolbar project-switch correctness](cases/toolbar-project-switch.md) — PostHog | TypeScript, Chrome extension | 1 |

[Complete contribution register →](CONTRIBUTIONS.md)

## Verification and AI-assisted engineering

Only public external contributions with verified merge, current maintainer approval, or explicit attribution in a merged maintainer PR are included. Released is a subset of directly merged and requires a specific upstream release reference. Approval is not shipment; merge is not a production deployment.

AI tools assist with codebase exploration, implementation and test development. Public PRs retain their original attribution and disclosure. Review, CI, regression evidence and upstream acceptance—not code volume or model output—are the basis of this portfolio. Test results are reported by upstream contributors and have not been independently rerun for this portfolio. No customer adoption, employment, affiliation or business results are implied.

Case order is editorial, based on technical complexity and potential product impact. New eligible PRs enter the register automatically until curated. The counts and evidence register are regenerated daily by [GitHub Actions](https://github.com/SREDNOFF/PORTFOLIO/actions/workflows/refresh.yml).

