# Browser error-handler interoperability

**PostHog · TypeScript, Browser SDK**

## Problem

Stopping or restarting exception autocapture could remove error handlers installed by other tools after the SDK initialized.

## Engineering solution

Remove the SDK-owned layer where possible and leave external wrappers intact; stopped capture becomes inert when a wrapper cannot be safely removed.

## Validation and limitations

Upstream release notes confirm preservation of window and console handlers.

## Upstream evidence

- [PostHog/posthog-js#5839](https://github.com/PostHog/posthog-js/pull/5839) · **Released** · [posthog-js@1.455.1](https://github.com/PostHog/posthog-js/releases/tag/posthog-js%401.455.1)
- [Related issue](https://github.com/PostHog/posthog-js/issues/5837)

[Return to portfolio](../README.md)
