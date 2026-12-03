"""E3 treaty-cards extension; synthetic structural tests and limited historical source checks.

Passing does not authenticate the external documents or represent a valid family relationship.
"""
from html.parser import HTMLParser
from pathlib import Path
import hashlib, json, subprocess, sys, unittest
from urllib.parse import urlparse
R=Path(__file__).parent
class Inspector(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.pictures=[];self.links=[];self.details=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='article' and 'history-card' in a.get('class',''):self.ids.append(a.get('id'))
        if tag=='img':self.pictures.append(a)
        if tag=='a':self.links.append(a.get('href',''))
        if tag=='details':self.details+=1
class TreatyCardsE3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((R/'data/treaty-cards-e3.json').read_text())
        cls.html=(R/'index.html').read_text()
        cls.e3=cls.html.split('<!-- NATIVE_TREATY_CARDS_START -->')[1].split('<!-- NATIVE_TREATY_CARDS_END -->')[0]
        cls.tags=Inspector();cls.tags.feed(cls.e3)
    def test_twelve_additive_new_treaties_not_e2_replacements(self):
        self.assertEqual(self.data['schema_version'],'0.3.0')
        self.assertFalse(self.data['comprehensive'])
        self.assertEqual(self.data['authority_effect'],'NONE')
        self.assertEqual(len(self.data['events']),12)
        self.assertEqual(len(self.tags.ids),12)
        self.assertEqual(len(set(self.tags.ids)),12)
        self.assertEqual(set(self.tags.ids),{x['id'] for x in self.data['events']})
        original=json.loads((R/'data/history-cards-e2.json').read_text())
        self.assertEqual(len(original['events']),12)
        self.assertFalse(set(self.tags.ids)&{x['id'] for x in original['events']})
    def test_sources_and_disagreements_are_distinct(self):
        dates=[];archive_count=0
        for c in self.data['events']:
            dates.append(c['date'])
            self.assertEqual(c['authority_effect'],'NONE')
            self.assertEqual(c['family_relation'],'NOT_ESTABLISHED')
            self.assertFalse(c['historical_truth_complete'])
            self.assertTrue(c['limit'])
            self.assertEqual(c['group'],['native','treaties'])
            self.assertTrue(c['sources'] and c['second'])
            for label,url in c['sources']+c['second']:
                self.assertTrue(label)
                self.assertEqual(urlparse(url).scheme,'https')
                self.assertIn(url,self.tags.links)
            if c['source_identifiers'].get('NARA_NAID'):
                archive_count+=1
                self.assertTrue(c['sources'][0][1].endswith(c['source_identifiers']['NARA_NAID']))
        self.assertEqual(dates,sorted(dates))
        self.assertEqual(archive_count,11)
    def test_1851_cannot_be_labeled_ratified(self):
        items=[c for c in self.data['events'] if c['id']=='native-horse-creek-1851']
        self.assertEqual(len(items),1)
        c=items[0]
        self.assertEqual(c['treaty_status'],'SIGNED_UNRATIFIED')
        self.assertIsNone(c['source_identifiers'].get('NARA_NAID'))
        self.assertIn('never ratified',c['limit'].lower())
        self.assertIn('Signed but not ratified',self.e3)
    def test_unique_local_images_not_photographic_evidence(self):
        self.assertEqual(len(self.tags.pictures),12)
        self.assertEqual(self.tags.details,12)
        hashes=[]
        for c in self.data['events']:
            a=c['artwork']
            self.assertEqual(a['classification'],'ILLUSTRATIVE_NOT_PRIMARY_EVIDENCE')
            self.assertIn('not a historical photograph',a['credit'])
            p=R/a['path']
            self.assertTrue(p.exists(),str(p))
            self.assertLess(p.stat().st_size,140000)
            self.assertGreater(p.stat().st_size,4000)
            hashes.append(hashlib.sha256(p.read_bytes()).hexdigest())
            self.assertTrue(any(x.get('src')==a['path'] and x.get('alt')==a['alt'] for x in self.tags.pictures))
        self.assertEqual(len(set(hashes)),12)
        self.assertEqual(self.e3.count('ILLUSTRATION · NOT ARCHIVAL MEDIA'),12)
    def test_generator_reproduces_exact_html(self):
        result=subprocess.run([sys.executable,str(R/'tools/render_treaties.py'),'--check'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
    def test_existing_reader_and_offline_behavior(self):
        self.assertIn('href="../index.html"',self.html)
        self.assertIn('href="../index.html#contribute"',self.html)
        script=(R/'living-room.js').read_text()
        for forbidden in ['fetch(', 'sendBeacon','XMLHttpRequest','WebSocket(','localStorage','indexedDB']:
            self.assertNotIn(forbidden,script)
        self.assertNotIn('<form',self.html)
        self.assertIn('Family login · planned',self.html)
    def test_total_24_and_chronological_relationships(self):
        self.assertIn('Showing 24 of 24 selected records.',self.html)
        self.assertIn('All 24 stories',self.html)
        self.assertEqual(len(self.data['edges']),11)
        ids={x['id'] for x in self.data['events']}
        for e in self.data['edges']:
            self.assertIn(e['from'],ids);self.assertIn(e['to'],ids)
            self.assertFalse(e['causation_inferred'])
    def test_no_family_membership_inferred_from_treaty(self):
        for e in self.data['events']:
            self.assertEqual(e['family_relation'],'NOT_ESTABLISHED')
            self.assertNotIn('YOU QUALIFY',json.dumps(e))
    def test_tribal_source_includes_choctaw_suquamish_navajo(self):
        byid={e['id']:e for e in self.data['events']}
        for id,domain in [('native-dancing-rabbit-1830','choctawnation.com'),('native-point-elliott-1855','suquamish.nsn.us'),('native-navajo-1868','navajo-nsn.gov')]:
            self.assertTrue(any(domain in link for _,link in byid[id]['second']))
if __name__=='__main__':unittest.main()
