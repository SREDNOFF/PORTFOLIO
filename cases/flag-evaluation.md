# Cross-SDK feature flag correctness

**PostHog · TypeScript, Python, Go, Rust, Kotlin**

## Problem

Local evaluators could disagree with the remote flags service when metadata filters were interpreted as caller properties, enrollment was ignored, or groups were reordered.

## Engineering solution

Implemented spec-aligned unsupported-filter handling in five SDKs; early-access enrollment in four SDKs; ordered conditions and early-exit semantics in the JVM SDK. Unknown metadata becomes inconclusive instead of producing an incorrect local decision. Missing enrollment falls back to the server.

## Validation and limitations

Regression tests exercise unsupported filters, cohorts, negation, dependencies, enrollment and rollout ordering. The Rust metadata PR reports 473 passing library tests after maintainer review; JVM enrollment reports 1,337 passing client tests and a known baseline server snapshot failure. See individual PRs for platform-specific caveats.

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
- [Related issue](https://github.com/PostHog/posthog/issues/137503)
- [Related issue](https://github.com/PostHog/posthog/issues/138580)

[Return to portfolio](../README.md)
