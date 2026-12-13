# Keeping Elastic test scripts on the right stack

**Elastic · Go, Docker**

## Problem

A developer could select a stack profile with `-p` and still run a script against the default stack. A Docker command inside the script could also connect to a different daemon from the one the runner used.

<a name="engineering-solution"></a>

## What I changed

I passed the runner’s resolved profile to scripts and forwarded five Docker client settings when present. An empty value stays unset, matching Docker CLI behavior.

## Validation and limitations

Both fixes exercise the script runner itself. Tests cover a selected profile, the default profile, all Docker variables, the host alone and no overrides. I did not run the integration suite or test against Podman.

## Upstream evidence

- [elastic/elastic-package#4245](https://github.com/elastic/elastic-package/pull/4245) · **Merged**
- [elastic/elastic-package#4258](https://github.com/elastic/elastic-package/pull/4258) · **Merged**
- [Issue #4240](https://github.com/elastic/elastic-package/issues/4240)
- [Issue #4249](https://github.com/elastic/elastic-package/issues/4249)

[Return to portfolio](../README.md)
