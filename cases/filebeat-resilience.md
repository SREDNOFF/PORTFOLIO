# Recovering from failed Filebeat syncs

**Elastic · Go, concurrency, observability**

## Problem

When a full sync failed, Filebeat’s legacy Okta, Entra ID, Jamf and Active Directory inputs could wait 24 hours before trying again. An incremental update could make an unhealthy input look healthy. A panic could stop it altogether.

<a name="engineering-solution"></a>

## What I changed

I moved four copies of the sync loop into one implementation. With the default settings, the first retry runs after 15 minutes. Each subsequent failure doubles the delay up to 24 hours. The loop catches panics within a sync and keeps the input marked `Degraded` until a full sync succeeds.

## Validation and limitations

The retry test failed on all four providers before the fix. With the race detector enabled, the legacy retry tests ran 1,035 times and the shared loop tests ran 3,560 times without a failure. I did not run tests with the `integration` tag.

Elastic backported the fix to [9.5 (#55019)](https://github.com/elastic/beats/pull/55019) and [9.6 (#55020)](https://github.com/elastic/beats/pull/55020). [The 9.6 backport is in v9.6.0](https://github.com/elastic/beats/compare/32d42176954deccbc07f7e22c208eda40b29849d...v9.6.0).

## Upstream evidence

- [elastic/beats#54935](https://github.com/elastic/beats/pull/54935) · **Released** · [v9.6.0](https://github.com/elastic/beats/releases/tag/v9.6.0)
- [Issue #54495](https://github.com/elastic/beats/issues/54495)

[Return to portfolio](../README.md)
