# Reproducible Elastic package tests

**Elastic · Go, Docker**

## Problem

Script tests could use a different stack profile or Docker daemon than the runner.

## Engineering solution

Pass the resolved profile and the supported Docker client environment variables into the script environment.

## Validation and limitations

Both PRs report real script-runner regression tests. Integration tests were not run for the profile fix.

## Upstream evidence

- [elastic/elastic-package#4245](https://github.com/elastic/elastic-package/pull/4245) · **Merged**
- [elastic/elastic-package#4258](https://github.com/elastic/elastic-package/pull/4258) · **Merged**
- [Related issue](https://github.com/elastic/elastic-package/issues/4240)
- [Related issue](https://github.com/elastic/elastic-package/issues/4249)

[Return to portfolio](../README.md)
