# MCP SDK telemetry and lifecycle

**PostHog · TypeScript, Node.js, MCP**

## Problem

Short-lived MCP runtimes could shut down before asynchronous analytics reached the client queue. Disabling response payload capture also removed useful result-level signals.

## Engineering solution

Added an explicit analytics flush that waits for pending captures, and a resultProperties hook that derives event properties independently of raw response capture.

## Validation and limitations

Both upstream PRs document the implementation and regression testing; see linked PRs for exact test scope. No claim is made about customer deployment.

## Upstream evidence

- [PostHog/posthog-js#5842](https://github.com/PostHog/posthog-js/pull/5842) · **Released** · [@posthog/mcp@1.8.0](https://github.com/PostHog/posthog-js/releases/tag/%40posthog/mcp%401.8.0)
- [PostHog/posthog-js#5843](https://github.com/PostHog/posthog-js/pull/5843) · **Released** · [@posthog/mcp@1.10.0](https://github.com/PostHog/posthog-js/releases/tag/%40posthog/mcp%401.10.0)
- [Related issue](https://github.com/PostHog/posthog-js/issues/5659)
- [Related issue](https://github.com/PostHog/posthog-js/issues/5661)

[Return to portfolio](../README.md)
