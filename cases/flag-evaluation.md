# Consistent feature flags across five SDKs

**PostHog · TypeScript, Python, Go, Rust, Kotlin**

## Problem

An app could pass its own `created_at` value and change a local flag decision. PostHog’s server uses the date it first saw the person. The two dates can differ, so the same flag could return different answers for the same person.

<a name="engineering-solution"></a>

## What I changed

I changed five SDKs to treat filters on unsupported metadata as inconclusive. Another condition can still decide the flag locally. If the result remains uncertain, the SDK can ask the server.

I also fixed early-access enrollment in four SDKs so an explicit opt-out takes precedence over rollout rules. On the JVM, I preserved condition order and made `early_exit` distinguish a rollout exclusion from a filter mismatch.

## Validation and limitations

Tests cover metadata, negated cohorts, dependent flags, enrollment and rollout order. Five of seven JVM ordering tests failed before the fix. The Rust suite passed all 473 library tests after a maintainer’s follow-up on macOS. Two unrelated timing tests were intermittent in parallel on Windows. For enrollment, 1,337 JVM client tests passed; the server suite had one Windows snapshot failure that also occurred on unchanged `main`.

## Upstream evidence

- [PostHog/posthog-android#996](https://github.com/PostHog/posthog-android/pull/996) · **Released** · [server-v2.26.1](https://github.com/PostHog/posthog-android/releases/tag/server-v2.26.1)
- [PostHog/posthog-android#997](https://github.com/PostHog/posthog-android/pull/997) · **Released** · [core-v7.0.4](https://github.com/PostHog/posthog-android/releases/tag/core-v7.0.4)
- [PostHog/posthog-android#998](https://github.com/PostHog/posthog-android/pull/998) · **Released** · [server-v2.27.1](https://github.com/PostHog/posthog-android/releases/tag/server-v2.27.1)
- [PostHog/posthog-go#464](https://github.com/PostHog/posthog-go/pull/464) · **Released** · [v2.3.0](https://github.com/PostHog/posthog-go/releases/tag/v2.3.0)
- [PostHog/posthog-go#465](https://github.com/PostHog/posthog-go/pull/465) · **Released** · [v2.3.1](https://github.com/PostHog/posthog-go/releases/tag/v2.3.1)
- [PostHog/posthog-js#5840](https://github.com/PostHog/posthog-js/pull/5840) · **Released** · [posthog-node@6.1.1](https://github.com/PostHog/posthog-js/releases/tag/posthog-node%406.1.1)
- [PostHog/posthog-js#5841](https://github.com/PostHog/posthog-js/pull/5841) · **Released** · [posthog-node@6.1.0](https://github.com/PostHog/posthog-js/releases/tag/posthog-node%406.1.0)
- [PostHog/posthog-python#1288](https://github.com/PostHog/posthog-python/pull/1288) · **Released** · [posthog-v8.2.8](https://github.com/PostHog/posthog-python/releases/tag/posthog-v8.2.8)
- [PostHog/posthog-rs#396](https://github.com/PostHog/posthog-rs/pull/396) · **Released** · [posthog-v1.5.0](https://github.com/PostHog/posthog-rs/releases/tag/posthog-v1.5.0)
- [PostHog/posthog-rs#397](https://github.com/PostHog/posthog-rs/pull/397) · **Released** · [posthog-v1.7.1](https://github.com/PostHog/posthog-rs/releases/tag/posthog-v1.7.1)
- [Issue #137503](https://github.com/PostHog/posthog/issues/137503)
- [Issue #138580](https://github.com/PostHog/posthog/issues/138580)

[Return to portfolio](../README.md)
