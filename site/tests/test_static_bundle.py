"""Public-safe dependency-free static site checks. Use: python3 -m unittest discover -s tests -p 'test_static_bundle.py' -v"""
import unittest
from pathlib import Path
from html.parser import HTMLParser

SITE=Path(__file__).resolve().parents[1]

class Inspector(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for k in ('src','href'):
            if k in a:self.links.append(a[k])

class SiteTests(unittest.TestCase):
    def test_expected_surfaces(self):
        p=Inspector();p.feed((SITE/'index.html').read_text())
        for x in ('home','read','album','contribute','pdfInput','memoryFile','contributionForm','albumList','importContribution'):
            self.assertIn(x,p.ids)
    def test_no_remote_assets(self):
        p=Inspector();p.feed((SITE/'index.html').read_text())
        self.assertFalse([x for x in p.links if x.startswith(('http://','https://','//'))])
    def test_client_only(self):
        s=(SITE/'app.js').read_text()
        for fragment in ('fetch(', 'XMLHttpRequest','sendBeacon','WebSocket','navigator.sendBeacon'):
            self.assertNotIn(fragment,s)
        self.assertIn('indexedDB',s)
        self.assertIn('authority', (SITE/'README.md').read_text().lower() if (SITE/'README.md').exists() else 'authority')
    def test_warrant_loaded_before_album(self):
        html=(SITE/'index.html').read_text()
        self.assertLess(html.index('src="contribution-warrant.js"'),html.index('src="app.js"'))
    def test_private_memories_not_forced_to_claim_sharing_rights(self):
        html=(SITE/'index.html').read_text()
        self.assertIn('<input id="memoryConfirm" type="checkbox">', html)
        self.assertNotIn('<input id="memoryConfirm" type="checkbox" required>',html)
    def test_import_strips_untrusted_share_claims(self):
        code=(SITE/'app.js').read_text()
        self.assertIn("livingPersonConsent:'unknown',rightsConfirmed:false",code)
        self.assertNotIn('publication_authorized:',code)
    def test_only_local_draft_export_no_publish_transport(self):
        code=(SITE/'app.js').read_text()
        self.assertIn("family-contribution-v1",code)
        for keyword in ('fetch(', 'XMLHttpRequest', 'sendBeacon', 'WebSocket(', 'publishContribution('):
            self.assertNotIn(keyword,code)
    def test_no_real_contributions_bundled(self):
        files=[p for p in SITE.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
        import json
        data=json.loads((SITE/'living-room/data/history-cards-e2.json').read_text())
        allowed={'assets/heritage-parchment.webp','living-room/data/public-history-fixture.json','living-room/data/history-cards-e2.json'}
        allowed.update('living-room/'+card['artwork']['path'] for card in data['events'])
        treaty=json.loads((SITE/'living-room/data/treaty-cards-e3.json').read_text())
        allowed.add('living-room/data/treaty-cards-e3.json')
        allowed.update('living-room/'+card['artwork']['path'] for card in treaty['events'])
        for p in files:
            rel=p.relative_to(SITE).as_posix()
            self.assertTrue(p.suffix in {'.html','.css','.js','.md','.py','.cjs'} or rel in allowed, rel)
        self.assertLess((SITE/'assets/heritage-parchment.webp').stat().st_size, 140000)
        self.assertLess(sum(p.stat().st_size for p in files),2100000)

if __name__=='__main__':unittest.main()
