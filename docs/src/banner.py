# Writes docs/images/banner-light.svg and banner-dark.svg (1280x320). With --social, writes social-preview.svg
# instead (the picture behind docs/images/social-preview.png; render it to 1280x640 PNG).
# Run: python3 docs/src/banner.py [output directory] [--social]
import os, sys
args = [a for a in sys.argv[1:] if a != '--social']
OUT = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'images')
SOCIAL = '--social' in sys.argv
T = {
 'light': dict(bg1='#ffffff', bg2='#eef3fb', dot='#0d1117', dota='0.07', panel='#ffffff', stroke='#c3ccd6', track='#e1e6ec', open='#c3ccd6',
               title='#1f2328', sub='#31363d', small='#59636e', name='#1f2328', dim='#59636e',
               gitlab='#e24329', todo='#59636e', doing='#0969da', done='#1a7f37'),
 'dark':  dict(bg1='#0d1117', bg2='#161b22', dot='#ffffff', dota='0.06', panel='#161b22', stroke='#30363d', track='#30363d', open='#3d444d',
               title='#e6edf3', sub='#c9d1d9', small='#8b949e', name='#e6edf3', dim='#8b949e',
               gitlab='#fc6d26', todo='#8b949e', doing='#58a6ff', done='#3fb950'),
}
# name, closed issues, all issues, state: bundles as GitLab holds them; Notion gets the counted result
BUNDLES = [
 ('Billing', 3, 5, 'In progress', 'doing'),
 ('Search', 4, 4, 'Done', 'done'),
 ('Onboarding', 0, 3, 'To do', 'todo'),
]
def panel(c):
    """The 700x232 panel in its own coordinates: source on the left, one arrow per row, the derived table on the right."""
    out = f'''
  <text x="40" y="44" class="mono" font-size="14" letter-spacing="1" fill="{c['dim']}">GITLAB</text>
  <text x="400" y="44" class="mono" font-size="14" letter-spacing="1" fill="{c['dim']}">NOTION</text>'''
    for i, (name, closed, total, state, key) in enumerate(BUNDLES):
        cy = 92 + i * 54
        col = c[key]
        out += f'''
  <text x="40" y="{cy+6}" class="mono" font-size="19" fill="{c['name']}">{name}</text>'''
        for j in range(total):
            cx = 188 + j * 20
            if j < closed:
                out += f'''
  <circle cx="{cx}" cy="{cy}" r="6" fill="{c['gitlab']}"/>'''
            else:
                out += f'''
  <circle cx="{cx}" cy="{cy}" r="5" fill="none" stroke="{c['open']}" stroke-width="2"/>'''
        share = closed / total
        out += f'''
  <line x1="304" y1="{cy}" x2="364" y2="{cy}" stroke="{c['dim']}" stroke-width="2" stroke-linecap="round"/>
  <path d="M358 {cy-6} L369 {cy} L358 {cy+6}" fill="none" stroke="{c['dim']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="400" y="{cy-3}" width="90" height="6" rx="3" fill="{c['track']}"/>'''
        if share > 0:
            out += f'''
  <rect x="400" y="{cy-3}" width="{90*share:.0f}" height="6" rx="3" fill="{col}"/>'''
        out += f'''
  <text x="508" y="{cy+6}" class="mono" font-size="17" fill="{c['name']}">{share*100:.0f}%</text>
  <text x="568" y="{cy+5}" class="mono" font-size="15" fill="{col}">{state}</text>'''
    return out
def svg(theme, social):
    c = T[theme]
    w, h = (1280, 640) if social else (1280, 320)
    r = 0 if social else 24
    head = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="roadmapper: derives a Notion roadmap from GitLab epics and milestones, one way">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
    <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{c['dot']}" opacity="{c['dota']}"/></pattern>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    </style>
  </defs>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'''
    title = f'road<tspan fill="{c["gitlab"]}">m</tspan>apper'
    if social:
        f = 1.2
        px, py = 220, 44
        body = f'''
  <g transform="translate({px} {py}) scale({f})">
  <rect width="700" height="232" rx="16" fill="{c['panel']}" stroke="{c['stroke']}" stroke-width="2"/>{panel(c)}
  </g>
  <text x="640" y="436" text-anchor="middle" class="mono" font-size="96" font-weight="700" fill="{c['title']}" letter-spacing="-2">{title}</text>
  <text x="640" y="500" text-anchor="middle" class="sans" font-size="36" fill="{c['sub']}">A Notion roadmap from GitLab</text>
  <text x="640" y="550" text-anchor="middle" class="sans" font-size="26" fill="{c['small']}">derived from epics and milestones · one way · no daemon</text>'''
    else:
        body = f'''
  <g transform="translate(48 44)">
  <rect width="700" height="232" rx="16" fill="{c['panel']}" stroke="{c['stroke']}" stroke-width="2"/>{panel(c)}
  </g>
  <text x="800" y="160" class="mono" font-size="68" font-weight="700" fill="{c['title']}" letter-spacing="-2">{title}</text>
  <text x="804" y="204" class="sans" font-size="26" fill="{c['sub']}">A Notion roadmap from GitLab</text>
  <text x="804" y="240" class="sans" font-size="19" fill="{c['small']}">epics and milestones · one way</text>'''
    return head + body + '\n</svg>\n'
if SOCIAL:
    open(os.path.join(OUT, 'social-preview.svg'), 'w', encoding='utf-8').write(svg('dark', True))
else:
    for th in T:
        open(os.path.join(OUT, f'banner-{th}.svg'), 'w', encoding='utf-8').write(svg(th, False))
