# Ivan Srednev · Forward Deployed AI Engineer

I build AI workflows for operations teams, integrating voice and messaging with their existing software. In open source, I work on SDKs, telemetry and recovery from partial failures.

[Engineering portfolio](https://github.com/SREDNOFF/PORTFOLIO) · [ivan@srednoff.agency](mailto:ivan@srednoff.agency)

<a name="engineering-portfolio"></a>

## Selected work

**[Client work · From voice note to broker brief](https://srednoff.agency/en/cases/ai-real-estate-lead-bot-dubai/)**

We delivered a Telegram assistant for a Dubai real estate agency in **10 days**. It turns a buyer’s texts and voice notes into a brief for a broker. The model extracts details; the application tracks what’s missing and stops prompting when the broker takes over.

**[PostHog · MCP analytics without raw tool responses](https://github.com/SREDNOFF/PORTFOLIO/blob/main/cases/mcp-telemetry.md)**

I added [`resultProperties`](https://github.com/PostHog/posthog-js/pull/5843) so an MCP server can log a result count without sending the results themselves to analytics. PostHog cites this implementation in its [cross-SDK proposal](https://github.com/PostHog/sdk-specs/pull/268). I also added [`analytics.flush()`](https://github.com/PostHog/posthog-js/pull/5842) for runtimes that shut down after each request.

**[Elastic · Filebeat recovery after a failed sync](https://github.com/SREDNOFF/PORTFOLIO/blob/main/cases/filebeat-resilience.md)**

For four identity providers, I cut the default wait before retrying a failed full sync from **24 hours to 15 minutes**. A successful incremental update can no longer hide the failure.

<a name="engineering-focus"></a>

## Open-source contributions

[![Open-source contributions, direct merges, releases and case studies](https://raw.githubusercontent.com/SREDNOFF/PORTFOLIO/main/assets/evidence.svg)](https://github.com/SREDNOFF/PORTFOLIO/blob/main/CONTRIBUTIONS.md)

[All case studies](https://github.com/SREDNOFF/PORTFOLIO#engineering-case-index) · [Pull requests and releases](https://github.com/SREDNOFF/PORTFOLIO/blob/main/CONTRIBUTIONS.md)

- **[PostHog feature flags](https://github.com/SREDNOFF/PORTFOLIO/blob/main/cases/flag-evaluation.md):** five SDKs now defer decisions that depend on [server-owned metadata](https://github.com/PostHog/posthog-js/pull/5840).
- **[Elastic esdiag](https://github.com/SREDNOFF/PORTFOLIO/blob/main/cases/esdiag-backpressure.md):** the exporter retries only the documents Elasticsearch rejects with `429` in an HTTP 200 response.
- **[CoW Protocol](https://github.com/SREDNOFF/PORTFOLIO/blob/main/cases/cow-rate-limits.md):** the order book SDK honors `Retry-After` and caps retries for rate-limited requests.
- **[Sentry CLI](https://github.com/SREDNOFF/PORTFOLIO/blob/main/cases/sentry-release-commits.md):** the CLI uses the previous release to avoid attributing the same commits twice.

I use AI to investigate bugs, develop fixes and write regression tests. [How I verify changes](https://github.com/SREDNOFF/PORTFOLIO#verification-and-ai-assisted-engineering).

<a name="contact"></a>

[Srednoff.Agency](https://srednoff.agency/en/) · [@SREDNOFF](https://github.com/SREDNOFF)
