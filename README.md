[![Ivan Srednev · Forward Deployed AI Engineer](assets/hero.svg)](https://github.com/SREDNOFF)

# Open-source engineering portfolio

My contributions to PostHog, Elastic, Sentry and CoW Protocol focus on how software behaves when data is missing, a process exits early or a request only partly succeeds. Each case links to the original pull request.

[Selected work](#selected-engineering-work) · [All case studies](#engineering-case-index) · [Pull requests and releases](CONTRIBUTIONS.md)

## Selected engineering work

**[PostHog · MCP analytics](cases/mcp-telemetry.md)** · I added a hook that lets a host log a search result count without sending the raw response to analytics. PostHog cites the change in its [cross-SDK proposal](https://github.com/PostHog/sdk-specs/pull/268).

**[PostHog · Five feature flag SDKs](cases/flag-evaluation.md)** · A caller’s own `created_at` value could change who saw a feature. Five SDKs now recognize when only the server has the data to decide.

**[Elastic · Filebeat](cases/filebeat-resilience.md)** · Four providers now retry a failed full sync after 15 minutes instead of 24 hours by default. Incremental updates no longer hide the failure.

**[Elastic · Elasticsearch exports](cases/esdiag-backpressure.md)** · HTTP 200 can hide individual rejections. The exporter now retries only the documents that hit a rate limit. Successful writes still count even if the retry fails.

## Open-source contributions

[![Contribution totals: selected PRs, direct merges, releases and case studies](assets/evidence.svg)](CONTRIBUTIONS.md)

**20 PRs merged upstream**, including **17 in published releases**. The [register](CONTRIBUTIONS.md) tracks **22 selected contributions**.

Approved but still open: **1** · Integrated through a maintainer’s PR: **1**

## Engineering case index

| Project | Case study | Stack | PRs |
|---|---|---|---:|
| PostHog | [Consistent feature flags across five SDKs](cases/flag-evaluation.md) | TypeScript, Python, Go, Rust, Kotlin | 10 |
| Elastic | [Recovering from failed Filebeat syncs](cases/filebeat-resilience.md) | Go, concurrency, observability | 1 |
| PostHog | [MCP analytics without raw tool responses](cases/mcp-telemetry.md) | TypeScript, Node.js, MCP | 2 |
| Elastic | [Retrying only rejected Elasticsearch documents](cases/esdiag-backpressure.md) | Rust, HTTP, distributed systems | 1 |
| CoW Protocol | [Respecting rate limits in the CoW order book SDK](cases/cow-rate-limits.md) | TypeScript, HTTP APIs | 1 |
| Sentry | [Attributing commits to the right Sentry release](cases/sentry-release-commits.md) | TypeScript, Git CLI | 1 |
| Elastic | [Keeping Elastic test scripts on the right stack](cases/elastic-package-testing.md) | Go, Docker | 2 |
| PostHog | [Preserving other tools’ browser error handlers](cases/browser-error-handlers.md) | TypeScript, Browser SDK | 1 |
| Elastic | [Counting a single IIS worker process](cases/perfmon.md) | Go, Windows PDH | 1 |
| PostHog | [Making screen readers announce the visible button text](cases/survey-accessibility.md) | TypeScript, React, accessibility | 1 |
| PostHog | [Verifying a project switch in the PostHog toolbar](cases/toolbar-project-switch.md) | TypeScript, Chrome extension | 1 |

<a name="verification-and-ai-assisted-engineering"></a>

## How I work

For a bug fix, I want a regression test that fails on the original code and passes with the patch. I also test the behavior that must stay unchanged. I use AI to trace unfamiliar code, explore fixes and write regression tests. I’m responsible for the changes I submit. The original pull requests document the tools, checks and limits of each test run.

The [contribution register](CONTRIBUTIONS.md) distinguishes direct merges from approvals and changes a maintainer integrated separately. [GitHub Actions](https://github.com/SREDNOFF/PORTFOLIO/actions/workflows/refresh.yml) checks for updates daily. I select the changes to write up as case studies.

[Ivan Srednev](https://github.com/SREDNOFF) · [Srednoff.Agency](https://srednoff.agency/en/) · [ivan@srednoff.agency](mailto:ivan@srednoff.agency)
