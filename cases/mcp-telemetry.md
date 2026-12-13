# MCP analytics without raw tool responses

**PostHog · TypeScript, Node.js, MCP**

## Problem

A search tool can return no results and still work correctly. A host that discarded the raw response had no easy way to record that distinction. On short-lived servers, even the event itself could disappear if the host shut down before the SDK queued it.

<a name="engineering-solution"></a>

## What I changed

I added `resultProperties` so hosts can extract a status or count before discarding the payload. The hook ignores reserved `$mcp_*` keys. Hosts choose which values to send; the SDK does not apply payload redaction to those values.

I also added `analytics.flush()`, which waits for captures already in progress, then flushes the client queue. For a streaming response, the host calls it when the stream ends.

## Validation and limitations

A PostHog reviewer [ran all 1,346 tests on `bf239f8`](https://github.com/PostHog/posthog-js/pull/5843#issuecomment-7205982882). All passed. Removing the rejection handler made the new regression test fail.

PostHog’s [cross-SDK proposal for host properties](https://github.com/PostHog/sdk-specs/pull/268) cites my JavaScript implementation in #5843 and identifies follow-up work for each SDK.

## Upstream evidence

- [PostHog/posthog-js#5842](https://github.com/PostHog/posthog-js/pull/5842) · **Released** · [@posthog/mcp@1.8.0](https://github.com/PostHog/posthog-js/releases/tag/%40posthog/mcp%401.8.0)
- [PostHog/posthog-js#5843](https://github.com/PostHog/posthog-js/pull/5843) · **Released** · [@posthog/mcp@1.10.0](https://github.com/PostHog/posthog-js/releases/tag/%40posthog/mcp%401.10.0)
- [Issue #5659](https://github.com/PostHog/posthog-js/issues/5659)
- [Issue #5661](https://github.com/PostHog/posthog-js/issues/5661)

[Return to portfolio](../README.md)
