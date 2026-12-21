"""Render public evidence and curated case studies from verified data."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HEADER="[![Ivan Srednev — Engineering portfolio](assets/hero.svg)](https://github.com/SREDNOFF)\n\n# Ivan Srednev | Engineering portfolio\n\n**Forward Deployed AI Engineer · AI Solutions & Automation Architect**\n\nI work across AI integrations, SDKs and resilient infrastructure. This portfolio brings together my contributions to established open-source projects: real issues, implementation decisions, regression tests and upstream results.\n\n[GitHub](https://github.com/SREDNOFF) · [Website](https://srednoff.agency/en/) · [Email](mailto:ivan@srednoff.agency)\n\n[Selected work](#selected-engineering-work) · [All cases](#engineering-case-index) · [Pull requests & releases](CONTRIBUTIONS.md)\n\n"
POLICY="<a name=\"verification-and-ai-assisted-engineering\"></a>\n\n## How I work\n\nI use AI as part of my engineering workflow — to explore unfamiliar codebases, investigate bugs, develop fixes and build regression tests. The focus is on understanding the problem, following upstream conventions and producing changes that hold up in review. Original PRs show the AI assistance and testing details.\n\nEvery contribution here links to a public pull request. Merged changes, maintainer-approved work and contributions integrated by maintainers are tracked separately; a release label links to a specific upstream release. The case studies highlight the technical problem, the solution and the validation reported in the PR.\n\nThis portfolio is updated daily through [GitHub Actions](https://github.com/SREDNOFF/PORTFOLIO/actions/workflows/refresh.yml). New contributions appear in the [full register](CONTRIBUTIONS.md) before being curated into case studies.\n\n"
HIGHLIGHTS=[["mcp-telemetry","PostHog · MCP observability","Make telemetry flush reliably in short-lived runtimes and extract useful event properties without retaining raw tool responses."],["flag-evaluation","PostHog · Cross-SDK correctness","Align local feature-flag evaluation with server behavior across TypeScript, Python, Go, Rust and Kotlin."],["filebeat-resilience","Elastic · Filebeat resilience","Recover failed identity synchronization with bounded backoff and panic recovery across legacy providers."],["esdiag-backpressure","Elastic · Elasticsearch backpressure","Retry only rejected bulk items while preserving successful writes and accurate batch accounting."]]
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
    readme = HEADER + f"## Open-source contributions\n\n[![Contribution metrics: public upstream PRs, merges, releases and case studies](assets/evidence.svg)](CONTRIBUTIONS.md)\n\n**{stats['qualifying']} contributions · {stats['merged']} merged directly · {stats['released']} included in releases**\n\nAlso tracked: **{stats['approved']} approved · {stats['credited']} integrated by a maintainer.** Released changes are part of the merged total. [View selected PRs and releases →](CONTRIBUTIONS.md)\n\n## Selected engineering work\n\n"
    active_slugs = {c['slug'] for c in cases if any(r.get('case') == c['slug'] for r in rows)}
    readme += '\n'.join(f"- **[{title}](cases/{slug}.md)** — {outcome}" for slug, title, outcome in HIGHLIGHTS if slug in active_slugs)
    readme += "\n- **[ethereum.org · Mobile slider reliability](https://github.com/ethereum/ethereum-org-website/pull/19865)** — Prevent stale Swiper touch handlers after slider teardown."
    readme += "\n\n## Engineering case index\n\n| Priority | Case | Stack | PRs |\n|---:|---|---|---:|\n"
    active=set()
    for c in cases:
        matched=[x for x in rows if x.get('case')==c['slug']]
        path=ROOT/'cases'/f"{c['slug']}.md"
        if not matched:
            if path.exists():
                path.unlink()
            continue
        active.add(c['slug'])
        readme+=f"| {c['rank']} | [{c['title']}](cases/{c['slug']}.md) — {c['organization']} | {c['stack']} | {len(matched)} |\n"
        content=f"# {c['title']}\n\n**{c['organization']} · {c['stack']}**\n\n## Problem\n\n{c['problem']}\n\n## Engineering solution\n\n{c['solution']}\n\n## Validation and limitations\n\n{c['validation']}\n\n## Upstream evidence\n\n"
        content+='\n'.join('- '+evidence(x) for x in matched)+'\n'
        content+='\n'.join(f'- [Related issue]({x})' for x in c['issues'])+'\n\n[Return to portfolio](../README.md)\n'
        path.write_text(content)
    readme+='\n[Contribution register →](CONTRIBUTIONS.md)\n\n'+POLICY
    (ROOT/'README.md').write_text(readme)
    register='# Open-source contributions\n\nSelected contributions to external open-source projects. Released changes are a subset of direct merges. Approved PRs are still open. Changes integrated through a maintainer’s PR are listed separately.\n\n| Priority | Contribution | Status | Release / attribution |\n|---:|---|---|---|\n'
    for x in rows:
        rel=x.get('release')
        extra=f"[{rel['tag']}]({rel['url']})" if rel else (f"[Maintainer PR]({x['upstream_url']})" if x.get('upstream_url') else '—')
        summary=x['summary'].replace('|','\\|').replace('\n',' ')
        register+=f"| {x['rank']} | [{x['repo']}#{x['number']}]({x['url']}) — {summary} | {x['status']} | {extra} |\n"
    (ROOT/'CONTRIBUTIONS.md').write_text(register)
if __name__=='__main__':
    render()
