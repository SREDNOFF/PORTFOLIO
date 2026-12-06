"""Render public evidence and curated case studies from verified data."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HEADER="# Ivan Srednev\n\n**Forward Deployed AI Engineer · AI Solutions & Automation Architect**\n\nOpen-source engineering portfolio: SDK correctness, resilient infrastructure, developer tooling and AI observability. Every listed contribution links to upstream evidence.\n\n[GitHub](https://github.com/srednoff888-art) · [Website](https://srednoff.agency/en/) · [ivan@srednoff.agency](mailto:ivan@srednoff.agency)\n\n"
POLICY="## AI-assisted engineering\n\nAI tools assist with codebase exploration, implementation and test development. Public PRs retain their original attribution and disclosure. Review, CI, regression evidence and upstream acceptance—not code volume or model output—are the basis of this portfolio. Test results are reported by upstream contributors and have not been independently rerun for this portfolio.\n\n## Verification policy\n\nOnly external public contributions with verified merge or current maintainer approval are listed. Credited maintainer transfers are separately labeled. Released is a subset of merged and requires a specific upstream release reference. No customer adoption, employment, affiliation or business results are implied. Case order is editorial, based on technical complexity and potential product impact. New eligible PRs appear in the evidence register until curated.\n"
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
    def count(s):
        return sum(x['status']==s for x in rows)
    readme=HEADER+f"## Verified contributions\n\n**{len(rows)} accepted contributions · {count('Released')} release-confirmed · {count('Merged')} merged (release unverified) · {count('Approved')} approved · {count('Accepted via maintainer PR')} credited through maintainer PR**\n\n## Selected engineering work\n\n| Priority | Case | Stack | PRs |\n|---:|---|---|---:|\n"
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
