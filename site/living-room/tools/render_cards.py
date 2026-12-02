"""Generate a static, offline-readable history card section from reviewed E2 JSON.

Usage: python3 tools/render_cards.py [--check]
No network calls, private data, or web scraping. The original E0 fixture is untouched.
"""
import argparse
from html import escape
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
START='<!-- HISTORY_CARDS_START -->'
END='<!-- HISTORY_CARDS_END -->'

def q(value):
    return escape(str(value),quote=True)

def anchor(item):
    return f'<a href="{q(item[1])}" target="_blank" rel="noopener noreferrer">{q(item[0])} ↗</a>'

def card(c):
    sources=''.join('<li>'+anchor(a)+'</li>' for a in c['sources'])
    other=''.join('<li>'+anchor(a)+'</li>' for a in c['second'])
    return f'''<article class="history-card" id="{q(c['id'])}" data-history-tags="{q(' '.join(c['group']))}" aria-labelledby="heading-{q(c['id'])}">
        <div class="history-card-image"><img src="{q(c['artwork']['path'])}" loading="lazy" decoding="async" alt="{q(c['artwork']['alt'])}"><span class="image-period">{q(c['short'])}</span><span class="image-disclosure">ILLUSTRATION · NOT ARCHIVAL MEDIA</span></div>
        <div class="history-card-copy"><p class="eyebrow">{q(c['instrument'])}</p><h3 id="heading-{q(c['id'])}">{q(c['title'])}</h3><p>{q(c['summary'])}</p>
          <details class="many-witnesses"><summary>Many witnesses <span aria-hidden="true">＋</span></summary><div class="witness-content"><p><strong>Historical date:</strong> {q(c['date'])}</p><p><strong>Document type:</strong> {q(c['instrument'])}</p><p><strong>Recorded participants:</strong> {q('; '.join(c['parties']))}</p><h4>Documented sources</h4><ul>{sources}</ul><h4>Additional historical perspective</h4><ul>{other}</ul><h4>What this does not prove</h4><p>{q(c['limit'])}</p><p class="artwork-limit">Image is a modern artistic illustration, not an image of the original document or event.</p></div></details>
          </div></article>'''

def section(data):
    return '<div class="record-grid" id="history-grid">\n'+'\n'.join(card(c) for c in data['events'])+'\n</div>'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    data=json.loads((BASE/'data/history-cards-e2.json').read_text())
    html_path=BASE/'index.html'; html=html_path.read_text()
    before,remaining=html.split(START,1)
    old,after=remaining.split(END,1)
    new='\n'+section(data)+'\n'
    if args.check:
        if old!=new:raise SystemExit('E2 HTML out of sync with source-linked fixture')
        print('E2 HTML matches reviewed fixture')
    else:
        html_path.write_text(before+START+new+END+after)

if __name__=='__main__':main()
