"""Synthetic, no-network smoke and evidence-boundary checks."""
import unittest
from pathlib import Path
from html.parser import HTMLParser

HERE=Path(__file__).parent
class Tags(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.links=[]
    def handle_starttag(self,tag,attrs):
        v=dict(attrs)
        if 'id' in v:self.ids.add(v['id'])
        if tag=='a' and 'href' in v:self.links.append(v['href'])
class LivingRoomTests(unittest.TestCase):
    def test_reading_surfaces(self):
        tags=Tags();tags.feed((HERE/'index.html').read_text())
        self.assertTrue({'room','guide','national-story','lder-reply'}.issubset(tags.ids))
    def test_existing_family_reader_preserved(self):
        tags=Tags();tags.feed((HERE/'index.html').read_text())
        self.assertIn('../index.html',tags.links)
    def test_three_official_source_urls(self):
        tags=Tags();tags.feed((HERE/'index.html').read_text())
        self.assertGreaterEqual(len([x for x in tags.links if x.startswith('https://www.archives.gov/')]),3)
        self.assertIn('https://www.familysearch.org/',tags.links)
        self.assertIn('https://www.wikitree.com/',tags.links)
    def test_no_network_or_silent_tracking(self):
        js=(HERE/'living-room.js').read_text()
        for bad in ('fetch(', 'sendBeacon', 'XMLHttpRequest', 'WebSocket(', 'localStorage', 'indexedDB'):
            self.assertNotIn(bad,js)
        html=(HERE/'index.html').read_text()
        self.assertNotIn('<form',html)
        self.assertNotIn('type="email"',html)
        self.assertIn('ILLUSTRATION · NOT ARCHIVAL MEDIA',html)
    def test_no_false_login_or_publication(self):
        html=(HERE/'index.html').read_text()
        self.assertIn('Family login · planned',html)
        self.assertIn('not enabled',html)
    def test_memory_path_never_demands_an_account(self):
        tags=Tags();tags.feed((HERE/'index.html').read_text())
        self.assertIn('../index.html#contribute',tags.links)
        self.assertIn('Memories belong here', (HERE/'index.html').read_text())
if __name__=='__main__':unittest.main()

class SourceFixtureTests(unittest.TestCase):
    def test_provenance_invariants(self):
        import json
        data=json.loads((HERE/'data/public-history-fixture.json').read_text())
        self.assertFalse(data['comprehensive'])
        self.assertFalse(data['latest_government_records_ingested'])
        self.assertEqual(data['authority_effect'],'NONE')
        dates=[]
        ids=set()
        for n in data['nodes']:
            self.assertTrue(n['document_url'].startswith('https://www.archives.gov/'))
            self.assertIn('source_perspective',n)
            self.assertIn('state',n)
            self.assertNotIn('VERIFIED_TRUTH',n['state'])
            dates.append(n['date']);ids.add(n['id'])
        self.assertEqual(len(ids),3)
        for edge in data['edges']:
            self.assertIn(edge['from'],ids)
            self.assertIn(edge['to'],ids)
            self.assertFalse(edge['causation_inferred'])
