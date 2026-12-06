"""Discover and verify public external PRs. Fail closed on incomplete API data."""
import json, os, re, urllib.parse, urllib.request
from pathlib import Path
from render import render
ROOT = Path(__file__).resolve().parents[1]
AUTHOR = 'SREDNOFF'
AUTHOR_ID = 288708798
# Historical attribution remains valid after the account rename.
AUTHOR_ALIASES = {'srednoff888-art', AUTHOR.lower()}
TOKEN = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
def api(path, payload=None):
    if not TOKEN:
        raise RuntimeError('GH_TOKEN is required')
    req = urllib.request.Request('https://api.github.com' + path,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.github+json',
                 'X-GitHub-Api-Version':'2022-11-28','Content-Type':'application/json','User-Agent':'portfolio-refresh'})
    with urllib.request.urlopen(req, timeout=45) as res:
        return json.load(res)
def pages(path):
    for i in range(1,101):
        r=api(path+('&' if '?' in path else '?')+f'per_page=100&page={i}')
        if isinstance(r,dict):
            if r.get('incomplete_results') or r.get('total_count',0)>1000:
                raise RuntimeError('Incomplete search; partition queries before updating')
            r=r['items']
        yield from r
        if len(r)<100:
            return
    raise RuntimeError('Pagination limit reached')
def get_pr(repo,n):
    return api(f'/repos/{repo}/pulls/{n}')
def approved(repo,n):
    owner,name=repo.split('/')
    r=api('/graphql',{'query':'query($o:String!,$r:String!,$n:Int!){repository(owner:$o,name:$r){pullRequest(number:$n){reviewDecision isDraft state}}}','variables':{'o':owner,'r':name,'n':n}})
    if r.get('errors'):
        raise RuntimeError('Could not verify review decision')
    p=r['data']['repository']['pullRequest']
    return p['reviewDecision']=='APPROVED' and not p['isDraft'] and p['state']=='OPEN'
def release_for(repo,n,sha,releases):
    for rel in releases:
        if rel['draft'] or rel['prerelease']:
            continue
        body=rel.get('body') or ''
        link=f'https://github.com/{repo}/pull/{n}'
        if re.search(re.escape(link)+r'(?!\d)',body,re.I) or (sha and re.search(r'(?<![0-9a-f])'+re.escape(sha[:7])+r'[0-9a-f]*(?![0-9a-f])',body,re.I)):
            return {'tag':rel['tag_name'],'url':rel['html_url']}
    return None
def main():
    old_rows=json.loads((ROOT/'data/contributions.json').read_text())
    old={(r['repo'].lower(),r['number']):r for r in old_rows}
    out=[]; release_cache={}
    query=f'author:{AUTHOR} is:pr is:public -user:{AUTHOR}'
    found=list(pages('/search/issues?q='+urllib.parse.quote(query)))
    found_keys={(i['repository_url'].split('/repos/',1)[1].lower(),i['number']) for i in found}
    if not found or set(old)-found_keys:
        raise RuntimeError('Known PR absent from search; preserve previous data')
    for item in found:
        repo=item['repository_url'].split('/repos/',1)[1]; n=item['number']
        if repo.split('/')[0].lower()==AUTHOR.lower():
            continue
        prior=old.get((repo.lower(),n),{})
        pr=get_pr(repo,n)
        if pr['user']['id'] != AUTHOR_ID or pr['base']['repo']['private'] or pr['draft']:
            continue
        release=None
        if pr['merged']:
            release=prior.get('release')
            if not release:
                if repo not in release_cache:
                    release_cache[repo]=list(pages(f'/repos/{repo}/releases'))
                release=release_for(repo,n,pr.get('merge_commit_sha'),release_cache[repo])
            status='Released' if release else 'Merged'
        elif pr['state']=='open' and approved(repo,n):
            status='Approved'
        elif prior.get('upstream_pr'):
            upstream=get_pr(repo,prior['upstream_pr']); body=upstream.get('body') or ''
            if not upstream['merged'] or not any(re.search(r'(?<![\w-])'+re.escape(alias)+r'(?![\w-])', body, re.I) for alias in AUTHOR_ALIASES) or not re.search(r'#'+str(n)+r'\b',body):
                continue
            status='Accepted via maintainer PR'
        else:
            continue
        row=dict(prior,repo=repo,number=n,url=pr['html_url'],summary=prior.get('summary',pr['title']),rank=prior.get('rank',999),status=status,release=release)
        if pr['merged']:
            row['merge_sha']=pr.get('merge_commit_sha')
        out.append(row)
    out.sort(key=lambda r:(r['rank'],r['repo'].lower(),r['number']))
    (ROOT/'data/contributions.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    render()
if __name__=='__main__':
    main()
