# Verifying a project switch in the PostHog toolbar

**PostHog · TypeScript, Chrome extension**

## Problem

The Chrome side panel could show an error even after switching projects. Both a successful switch and a refusal returned an HTML page with HTTP 200. Parsing that page as JSON always failed.

<a name="engineering-solution"></a>

## What I changed

I changed the panel to read the active project from `/api/users/@me` after the switch. It clears the error only when the session points to the requested project.

## Validation and limitations

Regression tests cover successful, refused and signed-out requests. I checked the built extension in Chromium against a mock host, not the live PostHog Cloud side panel.

A maintainer merged the change through #139166 and credited my original PR, #138308. The portfolio counts it separately from direct merges.

## Upstream evidence

- [PostHog/posthog#138308](https://github.com/PostHog/posthog/pull/138308) · **Accepted via maintainer PR** · [Maintainer PR](https://github.com/PostHog/posthog/pull/139166)
- [Issue #137142](https://github.com/PostHog/posthog/issues/137142)

[Return to portfolio](../README.md)
