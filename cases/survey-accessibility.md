# Accessible survey controls

**PostHog · TypeScript, React, accessibility**

## Problem

A hard-coded English accessible label replaced the configured or translated visible text.

## Engineering solution

Use visible button text as its accessible name and update automated selectors.

## Validation and limitations

PR documents a German-language regression test; upstream release notes confirm the change.

## Upstream evidence

- [PostHog/posthog-js#5829](https://github.com/PostHog/posthog-js/pull/5829) · **Released** · [posthog-js@1.453.2](https://github.com/PostHog/posthog-js/releases/tag/posthog-js%401.453.2)
- [Related issue](https://github.com/PostHog/posthog/issues/138783)

[Return to portfolio](../README.md)
