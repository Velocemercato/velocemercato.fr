"""Le Foot historique reste intact ; le portail et les pages sport sont séparés."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
def read(path):return (ROOT/path).read_text(encoding="utf-8")
SPORTS=("nba","nfl","f1","motogp","tennis","rugby","cyclisme","nhl","mlb","mma","ski")
class AccueilMultisportTests(unittest.TestCase):
 def test_foot_restored_with_robots(self):
  home=read("index.html")
  foot=read("foot/index.html")
  self.assertIn('id="actualites-du-jour"',home)
  self.assertIn('href="/foot/"',home)
  self.assertIn('id="feed-title"',foot)
  self.assertIn('id="pastille-tv"',foot)
  self.assertIn('id="feed"',foot)
  self.assertNotIn('id="vitrine"',home)
  self.assertIn('class="v2-hero"',foot)
  self.assertEqual(home.count('<!-- VM_ACTUS_VISIBLES_START -->'),1)
  self.assertEqual(home.count('<!-- VM_ACTUS_VISIBLES_END -->'),1)
  self.assertNotIn('id="vm-wow-app"',home)
  self.assertNotIn('src="/assets/home-multisport-wow.js?v=1"',home)
  self.assertIn('href="/mangas/"',home)
  self.assertIn('href="/multisport/"',home)
 def test_portal_sport_pages(self):
  portal=read("multisport/index.html")
  self.assertIn('data-mode="portal"',portal)
  self.assertIn('VM MANGAS',portal)
  self.assertIn('id="recent-list"',portal)
  self.assertIn('id="news-list"',portal)
  self.assertIn('class="banner"',portal)
  for sport in SPORTS:
   content=read(f"multisport/{sport}/index.html")
   self.assertIn(f'data-current-sport="{sport}"',content)
   self.assertIn('data-mode="sport"',content)
   for section in ('actualites','france','europe','international','feminin','resultats','videos'):
    self.assertIn(f'id="{section}"',content)
   self.assertIn('href="/mangas/"',content)
 def test_mascots(self):
  for sport in ("foot","nba","nfl","f1","motogp","tennis","ski"):
   svg=read(f"assets/mascottes/vm-{sport}.svg")
   ET.fromstring(svg)
   self.assertIn('>87</text>',svg)
 def test_no_fabricated_videos_or_scores(self):
  js=read("multisport/univers.js")
  for path in ('/multisport/actualites.json','/studio/diffusions.json'):self.assertIn(path,js)
  self.assertNotIn('/fil.json',js)
  self.assertIn("status==='published'",js)
  self.assertIn('textContent',js)
  self.assertIn('localStorage',js)
  self.assertNotIn('10:24',js)
if __name__=="__main__":unittest.main()
