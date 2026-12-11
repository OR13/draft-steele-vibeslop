import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
from xml.etree import ElementTree as ET

spec = importlib.util.spec_from_file_location('discovery', Path(__file__).parents[1] / 'scripts/site_discovery.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class DiscoveryTest(unittest.TestCase):
    def test_public_and_preview_metadata_and_repeat_runs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = '<html><head><title>Preview</title><meta content="old" name="description"></head><body><h1>Branches</h1><a href="draft-steele-vibeslop.html">Draft</a></body></html>'
            names = ['index.html', module.DRAFT, 'steele/example/index.html', 'steele/example/' + module.DRAFT, 'issues.html']
            for name in names:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(source)
            module.enhance(root)
            module.enhance(root)
            for name in names:
                result = (root / name).read_text()
                self.assertEqual(result.count('name="robots"'), 1)
                if name in ('index.html', module.DRAFT):
                    self.assertEqual(result.count('rel="canonical"'), 1)
                    self.assertEqual(result.count('name="description"'), 1)
                    self.assertIn('content="index,follow"', result)
                    data = json.loads(re.search(r'application/ld\+json">(.*?)</script>', result).group(1))
                    self.assertEqual(len(data['author']), 2)
                else:
                    self.assertIn('content="noindex,follow"', result)
                    self.assertNotIn('rel="canonical"', result)
            landing = (root / 'index.html').read_text()
            self.assertEqual(landing.count('<h1 '), 1)
            self.assertEqual(landing.count('id="about-draft"'), 1)
            self.assertIn('<h2>Branches</h2>', landing)
            self.assertEqual([e.text for e in ET.parse(root / 'sitemap.xml').iter() if e.tag.endswith('}loc')], [module.BASE, module.BASE + module.DRAFT])


if __name__ == '__main__':
    unittest.main()
