"""E2 offline public-history witness-card acceptance test; no user data or networks."""
from html.parser import HTMLParser
import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlparse
BASE=Path(__file__).parent

class HTMLAudit(HTMLParser):
    def __init__(self):
        super().__init__();self.cards=[];self.pictures=[];self.outbound=[];self.filters=[];self.details=0;self.source_labels=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='article' and 'history-card' in a.get('class','').split():self.cards.append(a.get('id'))
        if tag=='img': self.pictures.append(a)
        if tag=='a': self.outbound.append(a.get('href',''))
        if tag=='button' and 'data-history-filter' in a:self.filters.append(a['data-history-filter'])
        if tag=='details' and 'many-witnesses' in a.get('class',''):self.details+=1

class HistoryE2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((BASE/'data/history-cards-e2.json').read_text())
        cls.html=(BASE/'index.html').read_text()
        cls.tags=HTMLAudit();cls.tags.feed(cls.html.split('<!-- HISTORY_CARDS_START -->',1)[1].split('<!-- HISTORY_CARDS_END -->',1)[0]);cls.all_tags=HTMLAudit();cls.all_tags.feed(cls.html)
    def test_bounded_twelve_with_source_identity(self):
        d=self.data
        self.assertEqual(d['schema_version'],'0.2.0')
        self.assertFalse(d['comprehensive'])
        self.assertFalse(d['latest_government_records_ingested'])
        self.assertEqual(d['authority_effect'],'NONE')
        self.assertEqual(len(d['events']),12)
        self.assertEqual(len(self.tags.cards),12)
        self.assertEqual(set(self.tags.cards),{x['id'] for x in d['events']})
        self.assertEqual([x['date'] for x in d['events']],sorted(x['date'] for x in d['events']))
        for node in d['events']:
            self.assertEqual(node['authority_effect'],'NONE')
            self.assertFalse(node['historical_truth_complete'])
            self.assertTrue(node['sources'])
            self.assertTrue(node['second'])
            self.assertTrue(node['limit'])
            for label,url in node['sources']+node['second']:
                self.assertTrue(label and url.startswith('https://'))
                self.assertIn(url,self.tags.outbound)
    def test_images_local_unique_and_marked_as_illustrations(self):
        self.assertEqual(len(self.tags.pictures),12)
        observed=[]
        for n in self.data['events']:
            art=n['artwork']
            self.assertEqual(art['classification'],'ILLUSTRATIVE_NOT_PRIMARY_EVIDENCE')
            self.assertIn('not a contemporary photograph',art['credit'])
            image=BASE/art['path']
            self.assertTrue(image.is_file())
            self.assertGreater(image.stat().st_size,4000)
            self.assertLess(image.stat().st_size,120000)
            observed.append(hashlib.sha256(image.read_bytes()).hexdigest())
            self.assertTrue(any(a.get('src')==art['path'] and a.get('alt')==art['alt'] for a in self.tags.pictures))
        self.assertEqual(len(set(observed)),12)
        self.assertEqual(self.html.split('<!-- HISTORY_CARDS_START -->')[1].split('<!-- HISTORY_CARDS_END -->')[0].count('ILLUSTRATION · NOT ARCHIVAL MEDIA'),12)
        self.assertFalse(any(x['src'].startswith(('http:','https:','//')) for x in self.tags.pictures))
    def test_instruments_not_conflated(self):
        nodes={n['id']:n for n in self.data['events']}
        self.assertIn('NOT a treaty',nodes['aumf-2001']['instrument'])
        self.assertIn('statute',nodes['citizenship-1924']['instrument'].lower())
        self.assertIn('dispute',nodes['new-echota-1835']['limit'])
        self.assertIn('Cherokee Nation',nodes['hopewell-1785']['parties'])
        self.assertIn('Russian Empire',nodes['alaska-1867']['parties'])
        self.assertIn('Multilateral',nodes['nato-1949']['instrument'])
    def test_multiple_perspectives_and_no_causal_edges(self):
        d=self.data;ids={n['id'] for n in d['events']}
        self.assertEqual(len(d['edges']),11)
        for edge in d['edges']:
            self.assertIn(edge['from'],ids)
            self.assertIn(edge['to'],ids)
            self.assertEqual(edge['type'],'CHRONOLOGICALLY_PRECEDES')
            self.assertFalse(edge['causation_inferred'])
        native=[n for n in d['events'] if 'native' in n['group']]
        self.assertEqual(len(native),3)
        self.assertTrue(any('cherokee.org' in url for n in native for _,url in n['second']))
    def test_read_only_collapsible_sources_filter_no_silent_tracking(self):
        self.assertEqual(self.tags.details,12)
        self.assertEqual(set(self.all_tags.filters),{'all','founding','native','treaties','legislation','conflict'})
        js=(BASE/'living-room.js').read_text()
        for token in ('fetch(', 'XMLHttpRequest','sendBeacon','localStorage','indexedDB','WebSocket(','navigator.geolocation'):
            self.assertNotIn(token,js)
        self.assertNotIn('<form',self.html)
    def test_generated_markup_matches_source_fixture(self):
        import subprocess,sys
        result=subprocess.run([sys.executable,str(BASE/'tools/render_cards.py'),'--check'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
    def test_family_reader_unmodified(self):
        self.assertIn('href="../index.html"',self.html)
        self.assertIn('../index.html#contribute',self.all_tags.outbound)
        self.assertIn('Family login · planned',self.html)

if __name__=='__main__':unittest.main()
