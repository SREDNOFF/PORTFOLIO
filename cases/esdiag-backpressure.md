# Retrying only rejected Elasticsearch documents

**Elastic · Rust, HTTP, distributed systems**

## Problem

Elasticsearch can return HTTP 200 for a bulk request while rejecting individual documents with `429`. The exporter retried request-level rate limits but counted those documents as permanent failures.

<a name="engineering-solution"></a>

## What I changed

I changed the exporter to retry only the throttled documents, in their original order, using the existing backoff. Successful writes still count if the retry fails. A permanent mapping error stays out of the retry queue.

## Validation and limitations

One regression test starts with four item statuses: `201, 429, 400, 429`. Only items 2 and 4 go back. After one more retry of item 4, the exporter reports three writes, one error and one batch.

All 22 Elasticsearch exporter tests passed. The wider Windows suite had four failures, all reproducible on unchanged `main`.

## Upstream evidence

- [elastic/esdiag#470](https://github.com/elastic/esdiag/pull/470) · **Merged**
- [Issue #463](https://github.com/elastic/esdiag/issues/463)

[Return to portfolio](../README.md)
