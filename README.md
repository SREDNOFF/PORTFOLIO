[![Ivan Srednev — Engineering portfolio](assets/hero.svg)](https://github.com/SREDNOFF)

# Ivan Srednev | Engineering portfolio

**Forward Deployed AI Engineer · AI Solutions & Automation Architect**

I work across AI integrations, SDKs and resilient infrastructure. This portfolio brings together my contributions to established open-source projects: real issues, implementation decisions, regression tests and upstream results.

[GitHub](https://github.com/SREDNOFF) · [Website](https://srednoff.agency/en/) · [Email](mailto:ivan@srednoff.agency)

[Selected work](#selected-engineering-work) · [All cases](#engineering-case-index) · [Pull requests & releases](CONTRIBUTIONS.md)

## Open-source contributions

[![Contribution metrics: public upstream PRs, merges, releases and case studies](assets/evidence.svg)](CONTRIBUTIONS.md)

**23 contributions · 21 merged directly · 18 included in releases**

Also tracked: **1 approved · 1 integrated by a maintainer.** Released changes are part of the merged total. [View selected PRs and releases →](CONTRIBUTIONS.md)

## Selected engineering work

- **[PostHog · MCP observability](cases/mcp-telemetry.md)** — Make telemetry flush reliably in short-lived runtimes and extract useful event properties without retaining raw tool responses.
- **[PostHog · Cross-SDK correctness](cases/flag-evaluation.md)** — Align local feature-flag evaluation with server behavior across TypeScript, Python, Go, Rust and Kotlin.
- **[Elastic · Filebeat resilience](cases/filebeat-resilience.md)** — Recover failed identity synchronization with bounded backoff and panic recovery across legacy providers.
- **[Elastic · Elasticsearch backpressure](cases/esdiag-backpressure.md)** — Retry only rejected bulk items while preserving successful writes and accurate batch accounting.
- **[ethereum.org · Mobile slider reliability](https://github.com/ethereum/ethereum-org-website/pull/19865)** — Prevent stale Swiper touch handlers after slider teardown.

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

[Contribution register →](CONTRIBUTIONS.md)

<a name="verification-and-ai-assisted-engineering"></a>

## How I work

I use AI as part of my engineering workflow — to explore unfamiliar codebases, investigate bugs, develop fixes and build regression tests. The focus is on understanding the problem, following upstream conventions and producing changes that hold up in review. Original PRs show the AI assistance and testing details.

Every contribution here links to a public pull request. Merged changes, maintainer-approved work and contributions integrated by maintainers are tracked separately; a release label links to a specific upstream release. The case studies highlight the technical problem, the solution and the validation reported in the PR.

This portfolio is updated daily through [GitHub Actions](https://github.com/SREDNOFF/PORTFOLIO/actions/workflows/refresh.yml). New contributions appear in the [full register](CONTRIBUTIONS.md) before being curated into case studies.

