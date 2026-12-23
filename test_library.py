import tempfile, unittest
from pathlib import Path
from library import Library
class Tests(unittest.TestCase):
 def test_roundtrip(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'data.json'; x=Library(p,['a','b','c']); x.put(['d','e','f']); x.put(['g','h','i'],0); self.assertEqual(Library(p,[]).rows,[['g','h','i'],['d','e','f']]); x.export(Path(d)/'out.txt'); self.assertIn('g',(Path(d)/'out.txt').read_text())
 def test_invalid(self):
  with tempfile.TemporaryDirectory() as d:
   with self.assertRaises(ValueError): Library(Path(d)/'x',[]).put(['','b','c'])
if __name__=='__main__': unittest.main()
