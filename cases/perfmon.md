# Windows Perfmon instance accounting

**Elastic · Go, Windows PDH**

## Problem

Single wildcard instances could disappear from worker-process metrics; counter iteration order could overwrite a correct count.

## Engineering solution

Distinguish wildcard queries and retain the maximum count for the namespace, preserving non-wildcard behavior.

## Validation and limitations

PR reports a single-instance regression test; upstream review status is tracked separately. Approval does not mean release.

## Upstream evidence

- [elastic/beats#54934](https://github.com/elastic/beats/pull/54934) · **Approved**


[Return to portfolio](../README.md)
