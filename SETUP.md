# Maintenance

The daily GitHub Actions workflow runs at 06:17 UTC and can also be started manually from the Actions tab. It uses the repository's built-in GITHUB_TOKEN; no personal access token is required. Repository settings must allow Actions and workflow writes. If the external public GitHub API refuses the token or returns incomplete data, the run fails without pushing changes. Investigate logs before changing permissions. To render the current data offline, run `python3 scripts/render.py`. Curate case text in data/cases.json and verified PR data in data/contributions.json. New accepted PRs enter the register automatically; rank and case assignment are editorial. Never infer a release from a merge alone.

## Profile design

`assets/hero.svg` is a static local brand header. `assets/evidence.svg` is generated from verified contribution data by `scripts/render.py`; the public profile links to this asset, so metrics update without cross-repository write permissions or third-party image services. Run `python3 -m unittest discover -s tests` for offline regression checks. `PROFILE.md` is the canonical profile text; copy changes to SREDNOFF/SREDNOFF/README.md when editing the profile itself.
