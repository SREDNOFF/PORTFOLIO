# Filebeat entity analytics resilience

**Elastic · Go, concurrency, observability**

## Problem

Failed full syncs in four legacy identity providers waited until the next full-sync interval; panics stopped inputs and successful incremental updates could erase degraded status.

## Engineering solution

Extracted a shared sync loop, added bounded exponential backoff and panic recovery, and preserved degraded status until a successful full sync.

## Validation and limitations

PR reports race-enabled tests and stress runs: 1,035 legacy retry test executions and 3,560 shared sync-loop test executions without failure. Integration-tag tests were not run.

## Upstream evidence

- [elastic/beats#54935](https://github.com/elastic/beats/pull/54935) · **Merged**
- [Related issue](https://github.com/elastic/beats/issues/54495)

[Return to portfolio](../README.md)
