"""Render original terminal-style profile SVGs; optionally refresh public GitHub stats.

Run: python3 scripts/build_profile.py [--refresh]
No token, third-party stats widget, scheduled commits, or runtime dependencies.
"""
from datetime import datetime, timezone
from pathlib import Path
from html import escape
import argparse
import json
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
HANDLE = 'PANKAJBHADRECHA'


def get_json(path):
    request = urllib.request.Request('https://api.github.com/' + path,
        headers={'Accept': 'application/vnd.github+json', 'User-Agent': HANDLE + '-profile'})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def refresh():
    user = get_json('users/' + HANDLE)
    repos = []
    for page in range(1, 101):
        batch = get_json(f'users/{HANDLE}/repos?type=owner&per_page=100&page={page}')
        repos.extend(batch)
        if len(batch) < 100:
            break
    else:
        raise RuntimeError('Repository pagination exceeded expected bound; snapshot unchanged')
    stats = {'as_of_utc': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
             'public_repos': user['public_repos'], 'followers': user['followers'],
             'stars_owned_public_repos': sum(r['stargazers_count'] for r in repos)}
    (ROOT / 'assets/github-stats.json').write_text(json.dumps(stats, indent=2) + '\n')


THEMES = {
    'dark': {'bg': '#161b22', 'border': '#30363d', 'text': '#c9d1d9', 'muted': '#8b949e',
             'key': '#ffa657', 'value': '#a5d6ff', 'portrait': '#b5c5d1', 'green': '#7ee787'},
    'light': {'bg': '#f6f8fa', 'border': '#d0d7de', 'text': '#24292f', 'muted': '#57606a',
              'key': '#953800', 'value': '#0550ae', 'portrait': '#57606a', 'green': '#116329'},
}


def render(theme, mobile, stats, portrait):
    c = THEMES[theme]
    width, height = (520, 1138) if mobile else (1200, 704)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Pankaj Kumar — personal terminal</title>',
        '<desc id="desc">ASCII portrait derived from Pankaj’s supplied photo. IIT Delhi graduate; '
        'AI, product and analytics. GrapeRoot core team: product, strategy, growth and engineering. '
        'Projects: AegisRM, Local Speech Lab and Mac Cleanup. Public GitHub stats are dated snapshots.</desc>',
        f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="18" fill="{c["bg"]}" stroke="{c["border"]}"/>']
    def text(x, y, value, color='text', size=16, extra=''):
        parts.append(f'<text x="{x}" y="{y}" fill="{c[color]}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
                     f'font-size="{size}" xml:space="preserve" {extra}>{escape(str(value))}</text>')
    for i, color in enumerate(('#f78166','#e3b341','#56d364')):
        parts.append(f'<circle cx="{25+i*20}" cy="24" r="5" fill="{color}"/>')
    text(width-22, 29, '~/pankaj / about', 'muted', 12, 'text-anchor="end"')
    if mobile:
        px,py,size,step=102,65,11,11
        x,y,font=26,465,16
    else:
        px,py,size,step=30,84,14,16
        x,y,font=488,80,16
    for i,line in enumerate(portrait):
        text(px,py+i*step,line,'portrait',size)
    if not mobile:
        text(30,663,'PANKAJ KUMAR / IIT DELHI', 'muted', 12)
        text(30,684,'portrait → ASCII · photo supplied by me','muted',11)
    def row(key, value):
        nonlocal y
        # Fixed-width dotted leaders echo terminal system-information tools.
        label=(key+' ').ljust(23, '.')+' '
        parts.append(f'<text x="{x}" y="{y}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
                     f'font-size="{font}" xml:space="preserve"><tspan fill="{c["key"]}">{escape(label)}</tspan>'
                     f'<tspan fill="{c["value"]}">{escape(str(value))}</tspan></text>')
        y+=25 if not mobile else 23
    def section(name):
        nonlocal y
        y+=13
        text(x,y,'— '+name+' '+ '─'*(16 if mobile else 29-len(name)),'text',font)
        y+=26 if not mobile else 25
    text(x,y,'pankaj@github ~ $ whoami','green',font+1)
    y+=29
    row('Name','Pankaj Kumar')
    row('Focus','AI / Product / Analytics')
    row('Education','IIT Delhi · B.Tech 2025')
    row('Experience','Data Analyst @ HSBC')
    row('OS','macOS · Apple Silicon')
    section('GrapeRoot')
    row('Role','Core team contributor')
    row('Work','Product / Strategy')
    row('Also','Growth / Engineering')
    row('Product','Context for coding agents')
    row('Milestone','10K+ users / 60+ countries')
    section('Builds & tools')
    row('Building','AegisRM / Local Speech Lab')
    row('Also','Mac Cleanup · SwiftUI')
    row('Languages','Python / SQL / JS / Swift')
    row('Interests','Voice AI / Agent context')
    section('Public GitHub snapshot')
    row('Repositories',stats['public_repos'])
    row('Stars (owned repos)',stats['stars_owned_public_repos'])
    row('Followers',stats['followers'])
    y+=4
    text(x,y,stats['as_of_utc']+' · refresh manually','muted',11 if mobile else 12)
    y+=24
    text(x,y,'$ build → measure → iterate','green',font)
    parts.append('</svg>')
    return '\n'.join(parts)+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh',action='store_true',help='Fetch only public GitHub repository and account totals')
    args=parser.parse_args()
    if args.refresh:
        refresh()
    stats=json.loads((ROOT/'assets/github-stats.json').read_text())
    portrait=(ROOT/'assets/portrait.txt').read_text().splitlines()
    for theme in THEMES:
        for mobile in (False,True):
            suffix='-mobile' if mobile else ''
            path=ROOT/f'assets/terminal-{theme}{suffix}.svg'
            path.write_text(render(theme,mobile,stats,portrait))
            print('Rendered',path.relative_to(ROOT))


if __name__=='__main__':
    main()
