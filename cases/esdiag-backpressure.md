# Elasticsearch bulk export backpressure

**Elastic · Rust, HTTP, distributed systems**

## Problem

HTTP 200 bulk responses could contain per-document 429 failures; the exporter treated those as permanent failures and dropped documents.

## Engineering solution

Retry only rejected items in original order with existing backoff. Preserve successful-document counts across resend failures and avoid double-counting batches.

## Validation and limitations

PR reports all 22 exporter tests passing, including partial success, retry exhaustion and fatal resend failures. Four broader Windows failures also occurred on unchanged main.

## Upstream evidence

- [elastic/esdiag#470](https://github.com/elastic/esdiag/pull/470) · **Merged**
- [Related issue](https://github.com/elastic/esdiag/issues/463)

[Return to portfolio](../README.md)
