#!/usr/bin/env python3
"""Poll configured public GitHub branches and render aggregate and per-target feeds."""
import json, os, time, urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'config/repos.json'
STATE = ROOT / 'data/state.json'
PUBLIC = ROOT / 'public'
TOKEN = os.getenv('GH_TOKEN') or os.getenv('GITHUB_TOKEN')

repos = json.loads(CONFIG.read_text(encoding='utf-8'))
state = json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {"targets":{},"items":[]}
state.setdefault('targets', {})
state.setdefault('items', [])
known = {x['id'] for x in state['items']}
new_items = []

for target in repos:
    repo, branch = target['repo'], target['branch']
    key = repo + '@' + branch
    old = state['targets'].get(key, {})
    first_seen = not bool(old)
    url = f'https://api.github.com/repos/{repo}/commits?sha={urllib.parse.quote(branch)}&per_page=30'
    headers = {'Accept':'application/vnd.github+json','User-Agent':'commit-feed-monitor/1.0'}
    if TOKEN: headers['Authorization'] = 'Bearer ' + TOKEN
    if old.get('etag'): headers['If-None-Match'] = old['etag']
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode('utf-8'))
            etag = resp.headers.get('ETag')
        state['targets'][key] = {'etag':etag, 'last_sha': payload[0]['sha'] if payload else old.get('last_sha')}
        if first_seen: payload = payload[:1]
        for c in payload:
            sha = c['sha']; cid = key + ':' + sha
            if cid in known: continue
            msg = c.get('commit',{}).get('message','').splitlines()[0]
            author = c.get('commit',{}).get('author') or {}
            dt = author.get('date') or c.get('commit',{}).get('committer',{}).get('date') or datetime.now(timezone.utc).isoformat()
            item = {'id':cid,'repo':repo,'branch':branch,'sha':sha,'message':msg,'author':author.get('name') or 'unknown','date':dt,'url':c.get('html_url')}
            new_items.append(item); known.add(cid)
    except urllib.error.HTTPError as e:
        if e.code == 304: continue
        print(f'ERROR {key}: HTTP {e.code} {e.reason}')
        if e.code in (403,429): time.sleep(60)
    except Exception as e:
        print(f'ERROR {key}: {e}')
    time.sleep(1.5)

# Retain monitored targets' data only and preserve recent history.
active_keys = {target['repo'] + '@' + target['branch'] for target in repos}
state['items'] = sorted([x for x in new_items + state['items'] if x['repo']+'@'+x['branch'] in active_keys], key=lambda x:x['date'], reverse=True)[:500]
STATE.parent.mkdir(parents=True, exist_ok=True)
STATE.write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
PUBLIC.mkdir(parents=True,exist_ok=True)
items=state['items']
now=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def atom_feed(title, feed_id, filename, entries):
    return '<?xml version="1.0" encoding="utf-8"?>' + '<feed xmlns="http://www.w3.org/2005/Atom"><title>'+escape(title)+'</title><id>'+escape(feed_id)+'</id><updated>'+now+'</updated><link href="'+escape(filename)+'" rel="self"/>'+''.join(entries)+'</feed>'

def entry_for(x):
    title=escape(x['message'])
    url=escape(x['url']); date=escape(x['date']); ident=escape(x['id']); author=escape(x['author'])
    return f'<entry><id>tag:github.com,{date[:10]}:{ident}</id><title>{title}</title><link href="{url}"/><updated>{date}</updated><author><name>{author}</name></author><content type="text">{escape(x["sha"][:12])}</content></entry>'

all_entries=[entry_for(x) for x in items]
(PUBLIC/'atom.xml').write_text(atom_feed('GitHub Commit Monitor','urn:github-commit-monitor','atom.xml',all_entries),encoding='utf-8')
rss_items=[]
for x in items:
    title=escape(x['message'])
    url=escape(x['url']); date=escape(x['date']); ident=escape(x['id'])
    rss_items.append(f'<item><title>{title}</title><link>{url}</link><guid isPermaLink="false">{ident}</guid><pubDate>{date}</pubDate><description>{escape(x["sha"][:12])}</description></item>')
(PUBLIC/'rss.xml').write_text('<?xml version="1.0" encoding="utf-8"?><rss version="2.0"><channel><title>GitHub Commit Monitor</title><link>https://github.com/</link><description>Monitored commits</description><lastBuildDate>'+now+'</lastBuildDate>'+''.join(rss_items)+'</channel></rss>',encoding='utf-8')

for target in repos:
    repo, branch = target['repo'], target['branch']
    filename = repo.replace('/', '-') + '-' + branch + '.atom.xml'
    target_items = [x for x in items if x['repo']==repo and x['branch']==branch]
    entries = [entry_for(x) for x in target_items]
    feed_id = 'urn:github-commit-monitor:' + repo + ':' + branch
    (PUBLIC/filename).write_text(atom_feed(repo + ' (' + branch + ')',feed_id,filename,entries),encoding='utf-8')
print(f'Completed: {len(new_items)} new commits; {len(items)} aggregate entries; {len(repos)} individual Atom feeds.')
