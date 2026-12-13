# Respecting rate limits in the CoW order book SDK

**CoW Protocol · TypeScript, HTTP APIs**

## Problem

A server could ask the SDK to wait two seconds and receive another request after 100 milliseconds. A persistent `429` could trigger ten attempts on a fixed schedule.

<a name="engineering-solution"></a>

## What I changed

I limited the default policy to two retries for `429`. The SDK reads `Retry-After` as seconds or an HTTP date. It adds a randomized delay when the header is missing or invalid. If the server asks for more than five seconds, the SDK returns the error to the caller rather than retrying early.

## Validation and limitations

All 96 order book tests passed. The timing tests use a simulated clock and cover both header formats, retry limits and unchanged behavior for other errors. Browsers can read `Retry-After` only if the server exposes the header.

## Upstream evidence

- [cowprotocol/cow-sdk#1104](https://github.com/cowprotocol/cow-sdk/pull/1104) · **Released** · [sdk-order-book-v5.0.1](https://github.com/cowprotocol/cow-sdk/releases/tag/sdk-order-book-v5.0.1)

[Return to portfolio](../README.md)
