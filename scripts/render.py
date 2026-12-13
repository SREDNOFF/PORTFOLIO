"""Render public evidence and curated case studies from verified data."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HEADER = """[![Ivan Srednev · Forward Deployed AI Engineer](assets/hero.svg)](https://github.com/SREDNOFF)

# Open-source engineering portfolio

My contributions to PostHog, Elastic, Sentry and CoW Protocol focus on how software behaves when data is missing, a process exits early or a request only partly succeeds. Each case links to the original pull request.

[Selected work](#selected-engineering-work) · [All case studies](#engineering-case-index) · [Pull requests and releases](CONTRIBUTIONS.md)

"""
POLICY = """<a name="verification-and-ai-assisted-engineering"></a>

## How I work

For a bug fix, I want a regression test that fails on the original code and passes with the patch. I also test the behavior that must stay unchanged. I use AI to trace unfamiliar code, explore fixes and write regression tests. I’m responsible for the changes I submit. The original pull requests document the tools, checks and limits of each test run.

The [contribution register](CONTRIBUTIONS.md) distinguishes direct merges from approvals and changes a maintainer integrated separately. [GitHub Actions](https://github.com/SREDNOFF/PORTFOLIO/actions/workflows/refresh.yml) checks for updates daily. I select the changes to write up as case studies.

[Ivan Srednev](https://github.com/SREDNOFF) · [Srednoff.Agency](https://srednoff.agency/en/) · [ivan@srednoff.agency](mailto:ivan@srednoff.agency)
"""
HIGHLIGHTS = [
    ["mcp-telemetry","PostHog · MCP analytics","I added a hook that lets a host log a search result count without sending the raw response to analytics. PostHog cites the change in its [cross-SDK proposal](https://github.com/PostHog/sdk-specs/pull/268)."],
    ["flag-evaluation","PostHog · Five feature flag SDKs","A caller’s own `created_at` value could change who saw a feature. Five SDKs now recognize when only the server has the data to decide."],
    ["filebeat-resilience","Elastic · Filebeat","Four providers now retry a failed full sync after 15 minutes instead of 24 hours by default. Incremental updates no longer hide the failure."],
    ["esdiag-backpressure","Elastic · Elasticsearch exports","HTTP 200 can hide individual rejections. The exporter now retries only the documents that hit a rate limit. Successful writes still count even if the retry fails."],
]
METRICS_SVG="<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"1200\" height=\"164\" viewBox=\"0 0 1200 164\" role=\"img\" aria-labelledby=\"title desc\">\n<title id=\"title\">Open-source contributions</title><desc id=\"desc\">{qualifying} qualifying contributions, {merged} directly merged, {released} release-confirmed, {case_count} curated engineering cases.</desc>\n<rect x=\"1\" y=\"1\" width=\"1198\" height=\"162\" rx=\"14\" fill=\"#111923\" stroke=\"#344354\" stroke-width=\"2\"/>\n<g stroke=\"#344354\" stroke-width=\"1\"><path d=\"M300 24v116M600 24v116M900 24v116\"/></g>\n<g font-family=\"system-ui, -apple-system, 'Segoe UI', sans-serif\" text-anchor=\"middle\">\n<g fill=\"#f3f6fa\" font-size=\"57\" font-weight=\"700\"><text x=\"150\" y=\"81\">{qualifying}</text><text x=\"450\" y=\"81\">{merged}</text><text x=\"750\" y=\"81\" fill=\"#75e0bd\">{released}</text><text x=\"1050\" y=\"81\">{case_count}</text></g>\n<g fill=\"#c5d0dc\" font-size=\"22\" font-weight=\"500\"><text x=\"150\" y=\"122\">Contributions</text><text x=\"450\" y=\"122\">Merged</text><text x=\"750\" y=\"122\">Released</text><text x=\"1050\" y=\"122\">Case studies</text></g></g>\n</svg>\n"

def contribution_stats(rows, cases):
    statuses = [row['status'] for row in rows]
    return {
        'qualifying': len(rows),
        'merged': statuses.count('Merged') + statuses.count('Released'),
        'released': statuses.count('Released'),
        'approved': statuses.count('Approved'),
        'credited': statuses.count('Accepted via maintainer PR'),
        'case_count': sum(any(row.get('case') == c['slug'] for row in rows) for c in cases),
    }

def metrics_svg(stats):
    return METRICS_SVG.format(**stats)

def evidence(x):
    s=f"[{x['repo']}#{x['number']}]({x['url']}) · **{x['status']}**"
    if x.get('release'):
        s+=f" · [{x['release']['tag']}]({x['release']['url']})"
    if x.get('upstream_url'):
        s+=f" · [Maintainer PR]({x['upstream_url']})"
    return s
def render():
    rows=json.loads((ROOT/'data/contributions.json').read_text())
    cases=json.loads((ROOT/'data/cases.json').read_text())
    rows.sort(key=lambda x:(x['rank'],x['repo'].lower(),x['number']))
    stats = contribution_stats(rows, cases)
    assets = ROOT / 'assets'
    assets.mkdir(exist_ok=True)
    (assets / 'evidence.svg').write_text(metrics_svg(stats), encoding='utf-8')
    readme = HEADER + "## Selected engineering work\n\n"
    active_slugs = {c['slug'] for c in cases if any(r.get('case') == c['slug'] for r in rows)}
    readme += '\n\n'.join(f"**[{title}](cases/{slug}.md)** · {outcome}" for slug, title, outcome in HIGHLIGHTS if slug in active_slugs)
    readme += f"""

## Open-source contributions

[![Contribution totals: selected PRs, direct merges, releases and case studies](assets/evidence.svg)](CONTRIBUTIONS.md)

**{stats['merged']} PRs merged upstream**, including **{stats['released']} in published releases**. The [register](CONTRIBUTIONS.md) tracks **{stats['qualifying']} selected contributions**.

Approved but still open: **{stats['approved']}** · Integrated through a maintainer’s PR: **{stats['credited']}**

## Engineering case index

| Project | Case study | Stack | PRs |
|---|---|---|---:|
"""
    active=set()
    for c in cases:
        matched=[x for x in rows if x.get('case')==c['slug']]
        path=ROOT/'cases'/f"{c['slug']}.md"
        if not matched:
            if path.exists():
                path.unlink()
            continue
        active.add(c['slug'])
        readme+=f"| {c['organization']} | [{c['title']}](cases/{c['slug']}.md) | {c['stack']} | {len(matched)} |\n"
        content=f"# {c['title']}\n\n**{c['organization']} · {c['stack']}**\n\n## Problem\n\n{c['problem']}\n\n<a name=\"engineering-solution\"></a>\n\n## What I changed\n\n{c['solution']}\n\n## Validation and limitations\n\n{c['validation']}\n\n## Upstream evidence\n\n"
        content+='\n'.join('- '+evidence(x) for x in matched)+'\n'
        content+=''.join(f"- [Issue #{x.rsplit('/', 1)[-1]}]({x})\n" for x in c['issues'])
        content+='\n[Return to portfolio](../README.md)\n'
        path.write_text(content)
    readme+='\n'+POLICY
    (ROOT/'README.md').write_text(readme)
    register = """# Open-source contributions

[Engineering case studies](README.md#engineering-case-index) · [How I verify changes](README.md#how-i-work)

Each row links to my original pull request. **Released** means the change is in a published version and counts toward direct merges. **Merged** means I’ve verified the merge but not a release. **Approved** means the PR is still open. If a maintainer integrated the work in a separate PR, the last column links to it.

| Pull request | Change | Status | Release or maintainer PR |
|---|---|---|---|
"""
    for x in rows:
        rel=x.get('release')
        extra=f"[{rel['tag']}]({rel['url']})" if rel else (f"[Maintainer PR]({x['upstream_url']})" if x.get('upstream_url') else '—')
        summary=x['summary'].replace('|','\\|').replace('\n',' ')
        register+=f"| [{x['repo']}#{x['number']}]({x['url']}) | {summary} | {x['status']} | {extra} |\n"
    (ROOT/'CONTRIBUTIONS.md').write_text(register)
if __name__=='__main__':
    render()
