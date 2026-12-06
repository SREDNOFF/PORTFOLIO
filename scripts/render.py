"""Render public evidence and curated case studies from verified data."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HEADER="[![Ivan Srednev — Forward Deployed AI Engineer](assets/hero.svg)](https://github.com/SREDNOFF)\n\n# Engineering portfolio\n\n**Ivan Srednev · AI Solutions & Automation Architect**\n\nA public, evidence-led record of external open-source engineering: AI observability, SDK correctness, resilient infrastructure and developer tooling.\n\n[GitHub profile](https://github.com/SREDNOFF) · [Website](https://srednoff.agency/en/) · [ivan@srednoff.agency](mailto:ivan@srednoff.agency)\n\n[Case index](#engineering-case-index) · [Full PR register](CONTRIBUTIONS.md) · [Verification policy](#verification-and-ai-assisted-engineering)\n\n"
POLICY="## Verification and AI-assisted engineering\n\nOnly public external contributions with verified merge, current maintainer approval, or explicit attribution in a merged maintainer PR are included. Released is a subset of directly merged and requires a specific upstream release reference. Approval is not shipment; merge is not a production deployment.\n\nAI tools assist with codebase exploration, implementation and test development. Public PRs retain their original attribution and disclosure. Review, CI, regression evidence and upstream acceptance—not code volume or model output—are the basis of this portfolio. Test results are reported by upstream contributors and have not been independently rerun for this portfolio. No customer adoption, employment, affiliation or business results are implied.\n\nCase order is editorial, based on technical complexity and potential product impact. New eligible PRs enter the register automatically until curated. The counts and evidence register are regenerated daily by [GitHub Actions](https://github.com/SREDNOFF/PORTFOLIO/actions/workflows/refresh.yml).\n\n"
HIGHLIGHTS=[["mcp-telemetry","MCP telemetry","Prevent asynchronous capture loss in short-lived runtimes and derive useful telemetry without requiring raw tool-response capture."],["flag-evaluation","Cross-SDK correctness","Align local flag evaluation with the server across five language ecosystems."],["filebeat-resilience","Resilient infrastructure","Introduce bounded retry scheduling and panic recovery in legacy identity synchronization."],["esdiag-backpressure","Distributed-system reliability","Retry rejected Elasticsearch bulk items without resending successful documents."]]
METRICS_SVG="<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"1200\" height=\"166\" viewBox=\"0 0 1200 166\" role=\"img\" aria-labelledby=\"title desc\">\n<title id=\"title\">Verified contribution evidence</title><desc id=\"desc\">{qualifying} qualifying contributions, {merged} directly merged, {released} release-confirmed, {case_count} curated engineering cases.</desc>\n<rect x=\"1\" y=\"1\" width=\"1198\" height=\"164\" rx=\"15\" fill=\"#101b2c\" stroke=\"#30455b\" stroke-width=\"2\"/>\n<g stroke=\"#30455b\" stroke-width=\"1\"><path d=\"M300 24v118M600 24v118M900 24v118\"/></g>\n<g font-family=\"system-ui, -apple-system, 'Segoe UI', sans-serif\" text-anchor=\"middle\"><g fill=\"#eaf4f8\" font-size=\"58\" font-weight=\"700\"><text x=\"150\" y=\"82\">{qualifying}</text><text x=\"450\" y=\"82\">{merged}</text><text x=\"750\" y=\"82\" fill=\"#59d7c0\">{released}</text><text x=\"1050\" y=\"82\">{case_count}</text></g><g fill=\"#b9c9d8\" font-size=\"20\" font-weight=\"500\"><text x=\"150\" y=\"122\">Qualifying PRs</text><text x=\"450\" y=\"122\">Directly merged</text><text x=\"750\" y=\"122\">Release-confirmed</text><text x=\"1050\" y=\"122\">Curated cases</text></g></g>\n</svg>\n"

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
    readme = HEADER + f"## Verified contribution evidence\n\n[![Live contribution metrics](assets/evidence.svg)](CONTRIBUTIONS.md)\n\n**{stats['qualifying']} qualifying contributions · {stats['merged']} directly merged · {stats['released']} release-confirmed · {stats['approved']} approved · {stats['credited']} credited through maintainer PR**\n\nRelease-confirmed contributions are included in the directly merged count. Approved and credited transfers are separate categories. [Inspect every source →](CONTRIBUTIONS.md)\n\n## Featured engineering outcomes\n\n"
    active_slugs = {c['slug'] for c in cases if any(r.get('case') == c['slug'] for r in rows)}
    readme += '\n'.join(f"- **[{title}](cases/{slug}.md)** — {outcome}" for slug, title, outcome in HIGHLIGHTS if slug in active_slugs)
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
    readme+='\n[Complete contribution register →](CONTRIBUTIONS.md)\n\n'+POLICY
    (ROOT/'README.md').write_text(readme)
    register='# Verified contribution register\n\nStatuses are mutually exclusive display labels. Released changes are also merged. Approved changes have not necessarily shipped.\n\n| Priority | Contribution | Status | Release / attribution |\n|---:|---|---|---|\n'
    for x in rows:
        rel=x.get('release')
        extra=f"[{rel['tag']}]({rel['url']})" if rel else (f"[Maintainer PR]({x['upstream_url']})" if x.get('upstream_url') else '—')
        summary=x['summary'].replace('|','\\|').replace('\n',' ')
        register+=f"| {x['rank']} | [{x['repo']}#{x['number']}]({x['url']}) — {summary} | {x['status']} | {extra} |\n"
    (ROOT/'CONTRIBUTIONS.md').write_text(register)
if __name__=='__main__':
    render()
