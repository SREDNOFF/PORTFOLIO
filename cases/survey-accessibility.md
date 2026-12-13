# Making screen readers announce the visible button text

**PostHog · TypeScript, React, accessibility**

## Problem

A German survey could show “Feedback starten” while a screen reader announced “Submit survey”. The same English label replaced the names of the Next and Close buttons.

<a name="engineering-solution"></a>

## What I changed

I removed the fixed `aria-label` so each button takes its accessible name from the text on screen. I also updated test selectors to use the words a person sees.

## Validation and limitations

The German regression test failed before the change. All 725 survey tests passed with the fix. I updated the browser tests but did not run Playwright locally.

## Upstream evidence

- [PostHog/posthog-js#5829](https://github.com/PostHog/posthog-js/pull/5829) · **Released** · [posthog-js@1.453.2](https://github.com/PostHog/posthog-js/releases/tag/posthog-js%401.453.2)
- [Issue #138783](https://github.com/PostHog/posthog/issues/138783)

[Return to portfolio](../README.md)
