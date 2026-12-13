# MCP SDK telemetry and lifecycle

**PostHog · TypeScript, Node.js, MCP**

## Problem

Short-lived MCP runtimes could shut down before asynchronous analytics reached the client queue. Disabling response payload capture also removed useful result-level signals.

## Engineering solution

Added `analytics.flush()` to wait for pending captures before flushing the client queue. The `resultProperties` hook lets hosts record a status or item count without retaining the raw response. It ignores reserved `$mcp_*` keys.

## Validation and limitations

A PostHog reviewer [confirmed that all 1,346 tests passed on `bf239f8`](https://github.com/PostHog/posthog-js/pull/5843#issuecomment-7205982882) and that removing the rejection handler made the new regression test fail.

PostHog’s [merged proposal for a cross-SDK host properties specification](https://github.com/PostHog/sdk-specs/pull/268) cites #5843 as the JavaScript implementation.

## Upstream evidence

- [PostHog/posthog-js#5842](https://github.com/PostHog/posthog-js/pull/5842) · **Released** · [@posthog/mcp@1.8.0](https://github.com/PostHog/posthog-js/releases/tag/%40posthog/mcp%401.8.0)
- [PostHog/posthog-js#5843](https://github.com/PostHog/posthog-js/pull/5843) · **Released** · [@posthog/mcp@1.10.0](https://github.com/PostHog/posthog-js/releases/tag/%40posthog/mcp%401.10.0)
- [Related issue](https://github.com/PostHog/posthog-js/issues/5659)
- [Related issue](https://github.com/PostHog/posthog-js/issues/5661)

[Return to portfolio](../README.md)
