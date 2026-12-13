# Attributing commits to the right Sentry release

**Sentry · TypeScript, Git CLI**

## Problem

When no repository integration matched, the CLI sent the most recent commits up to a fixed depth. Two consecutive releases could list the same commits.

<a name="engineering-solution"></a>

## What I changed

I changed the fallback to use `previous..HEAD` when the previous release’s commit is an ancestor of `HEAD`. If the commit is outside the available history, the CLI warns and uses the existing depth limit. The first release still uses that limit.

## Validation and limitations

Tests run the command in a temporary Git repository with a mocked API. Three failed before the change. The targeted Windows run had 169 passes and six path-related failures, all six reproducible on `main`. I did not run the full quality gate.

## Upstream evidence

- [getsentry/toolkit#2478](https://github.com/getsentry/toolkit/pull/2478) · **Released** · [cli@4.0.0](https://github.com/getsentry/toolkit/releases/tag/cli%404.0.0)
- [Issue #2472](https://github.com/getsentry/toolkit/issues/2472)

[Return to portfolio](../README.md)
