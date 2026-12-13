# Preserving other tools’ browser error handlers

**PostHog · TypeScript, Browser SDK**

## Problem

When PostHog stopped or restarted error capture, it could restore an old handler and silently disconnect a tool installed after it.

<a name="engineering-solution"></a>

## What I changed

I changed the SDK to remove its own wrapper when it can do so safely. If another tool wraps it, the old layer stops capturing but continues forwarding errors. Restarting capture then records each error once.

## Validation and limitations

Six regression tests failed on the original code. They cover keeping a later handler active and avoiding duplicate capture after restart for `window.onerror`, `window.onunhandledrejection` and `console.error`. All 141 exception capture tests passed with the fix. A Chromium check also covered 50 restarts under two wrapper layers.

## Upstream evidence

- [PostHog/posthog-js#5839](https://github.com/PostHog/posthog-js/pull/5839) · **Released** · [posthog-js@1.455.1](https://github.com/PostHog/posthog-js/releases/tag/posthog-js%401.455.1)
- [Issue #5837](https://github.com/PostHog/posthog-js/issues/5837)

[Return to portfolio](../README.md)
