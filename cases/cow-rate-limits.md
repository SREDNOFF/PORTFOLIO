# CoW SDK rate-limit handling

**CoW Protocol · TypeScript, HTTP APIs**

## Problem

Order-book requests ignored Retry-After and could retry persistent rate limiting ten times on a deterministic schedule.

## Engineering solution

Parse delay-seconds and HTTP-date Retry-After, cap 429 retries at two, use jitter for missing or invalid headers and fail rather than retry early when the requested delay exceeds the supported bound.

## Validation and limitations

The PR documents timing behavior and regression validation. The change bounds retry amplification; no production traffic measurements are claimed.

## Upstream evidence

- [cowprotocol/cow-sdk#1104](https://github.com/cowprotocol/cow-sdk/pull/1104) · **Released** · [sdk-order-book-v5.0.1](https://github.com/cowprotocol/cow-sdk/releases/tag/sdk-order-book-v5.0.1)


[Return to portfolio](../README.md)
