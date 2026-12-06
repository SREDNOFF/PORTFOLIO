# Toolbar project-switch correctness

**PostHog · TypeScript, Chrome extension**

## Problem

A successful project switch could display an error because an HTTP 200 response with HTML did not establish the active project.

## Engineering solution

Verify the active project through the current-user endpoint and retain the error when switching actually fails.

## Validation and limitations

The merged maintainer PR explicitly credits the original contribution and documents mock-host screenshots and regression tests. The real PostHog Cloud side panel was not tested.

## Upstream evidence

- [PostHog/posthog#138308](https://github.com/PostHog/posthog/pull/138308) · **Accepted via maintainer PR** · [Maintainer PR](https://github.com/PostHog/posthog/pull/139166)
- [Related issue](https://github.com/PostHog/posthog/issues/137142)

[Return to portfolio](../README.md)
