# Counting a single IIS worker process

**Elastic · Go, Windows PDH**

## Problem

Metricbeat omitted the worker count when IIS ran a single `w3wp` process. With multiple workers, a counter that missed a sample could overwrite a correct count.

<a name="engineering-solution"></a>

## What I changed

I used the wildcard in the query to distinguish a single worker from an aggregate counter such as `_Total`. The code keeps the highest count across counters in the same namespace, so iteration order no longer changes the result.

## Validation and limitations

The single-instance regression test failed before the fix. On Windows 10, a live `explorer*` query went from a missing count to `1`, while `_Total` stayed uncounted. All package tests passed. I did not run the IIS metricset on a live server.

## Upstream evidence

- [elastic/beats#54934](https://github.com/elastic/beats/pull/54934) · **Approved**
- [Issue #54508](https://github.com/elastic/beats/issues/54508)

[Return to portfolio](../README.md)
