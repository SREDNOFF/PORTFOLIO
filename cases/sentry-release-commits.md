# Release commit attribution

**Sentry · TypeScript, Git CLI**

## Problem

Without a matching repository integration, consecutive releases could reuse an overlapping fixed-depth set of commits.

## Engineering solution

Resolve the previous release commit and use its range to HEAD when it is an ancestor. Preserve a warned fallback for unavailable history or rewritten branches.

## Validation and limitations

PR documents coverage for fallback paths, ancestry checks and shallow history behavior.

## Upstream evidence

- [getsentry/toolkit#2478](https://github.com/getsentry/toolkit/pull/2478) · **Released** · [cli@4.0.0](https://github.com/getsentry/toolkit/releases/tag/cli%404.0.0)
- [Related issue](https://github.com/getsentry/toolkit/issues/2472)

[Return to portfolio](../README.md)
