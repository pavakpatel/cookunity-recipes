"""Checks for the generated public collection; run after build_collection.py."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
NEW_IDS = {'11610', '10792', '7503', '10111091'}


class CollectionTests(unittest.TestCase):
    def test_additions_have_sources_photos_and_estimated_recipes(self):
        recipes = json.loads((ROOT / 'recipes.json').read_text())
        by_id = {r['id']: r for r in recipes}
        self.assertTrue(NEW_IDS <= by_id.keys(), 'Four researched additions are missing')
        self.assertEqual(len(recipes), len(by_id))
        self.assertEqual(len(recipes), 18)
        page = (ROOT / 'index.html').read_text()
        markdown = (ROOT / 'recipes.md').read_text()
        for id_ in NEW_IDS:
            r = by_id[id_]
            self.assertTrue(r['groups'] and r['steps'])
            self.assertIn('cookunity.com/meals/', r['source']['url'])
            self.assertTrue((ROOT / r['photo']['path']).is_file())
            self.assertGreater((ROOT / r['photo']['path']).stat().st_size, 1000)
            self.assertIn(f'id="meal-{id_}"', page)
            self.assertIn(f'id="meal-{id_}"', markdown)
            self.assertIsNone(r['source']['nutrition']['portion_g'])
            self.assertIsNone(r['source']['nutrition']['sugar_g'])
        self.assertNotIn('None g', page + markdown)
        self.assertIn('not published', page)
        self.assertIn('Original, untested reconstruction', page)


if __name__ == '__main__':
    unittest.main()
