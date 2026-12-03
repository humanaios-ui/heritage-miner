"""Render an additive, public-only twelve-treaty gallery from JSON, no network access.

Does not change the 12 original E2 records or the family reader.
"""
from pathlib import Path
from html import escape
import argparse, json
from render_cards import card
BASE=Path(__file__).resolve().parents[1]
START='<!-- NATIVE_TREATY_CARDS_START -->'
END='<!-- NATIVE_TREATY_CARDS_END -->'

def section(events):
    blocks=[]
    for c in events:
        markup=card(c)
        status='Signed but not ratified' if c['treaty_status']=='SIGNED_UNRATIFIED' else 'NARA ratified-treaties series'
        extra=f'<p><strong>Archive status:</strong> {escape(status)}</p><p><strong>Family connection:</strong> Not established by this record. Requires separate lineage evidence.</p>'
        markup=markup.replace('<h4>Documented sources</h4>',extra+'<h4>Documented sources</h4>')
        blocks.append(markup)
    return '<div class="record-grid" id="native-treaty-grid">\n'+'\n'.join(blocks)+'\n</div>'

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
    data=json.loads((BASE/'data/treaty-cards-e3.json').read_text())
    assert len(data['events'])==12
    html_path=BASE/'index.html';html=html_path.read_text()
    before,rest=html.split(START,1);old,after=rest.split(END,1)
    expected='\n'+section(data['events'])+'\n'
    if args.check:
        if old!=expected:raise SystemExit('E3 markup does not match source fixture')
        print('E3 treaty gallery matches source fixture')
    else:
        html_path.write_text(before+START+expected+END+after)
if __name__=='__main__':main()
