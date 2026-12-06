"""Offline regression tests for portfolio evidence rendering."""
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from render import contribution_stats, metrics_svg

class MetricsTest(unittest.TestCase):
    def test_release_subset_and_separate_categories(self):
        rows = [
            {'status': 'Released', 'case': 'a'},
            {'status': 'Merged', 'case': 'a'},
            {'status': 'Approved', 'case': 'b'},
            {'status': 'Accepted via maintainer PR', 'case': 'c'},
        ]
        stats = contribution_stats(rows, [{'slug': 'a'}, {'slug': 'b'}, {'slug': 'c'}, {'slug': 'empty'}])
        self.assertEqual(stats, dict(qualifying=4, merged=2, released=1, approved=1, credited=1, case_count=3))
        self.assertEqual(stats['qualifying'], stats['merged'] + stats['approved'] + stats['credited'])

    def test_metrics_svg_is_valid_and_accessible(self):
        stats = dict(qualifying=4, merged=2, released=1, approved=1, credited=1, case_count=3)
        svg = metrics_svg(stats)
        root = ET.fromstring(svg)
        self.assertEqual(root.tag, '{http://www.w3.org/2000/svg}svg')
        self.assertIn('4 qualifying contributions, 2 directly merged, 1 release-confirmed, 3 curated engineering cases.', svg)
        self.assertNotIn('{qualifying}', svg)


class PortfolioSnapshotTest(unittest.TestCase):
    def test_generated_showcase_matches_checked_in_files(self):
        import shutil
        import tempfile
        from unittest.mock import patch
        import render as renderer

        original = renderer.ROOT
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(original / 'data', root / 'data')
            (root / 'cases').mkdir()
            with patch.object(renderer, 'ROOT', root):
                renderer.render()
            for path in ('README.md', 'CONTRIBUTIONS.md', 'assets/evidence.svg'):
                self.assertEqual(
                    (root / path).read_text(encoding='utf-8'),
                    (original / path).read_text(encoding='utf-8'),
                    f'{path} must match the renderer',
                )

if __name__ == '__main__':
    unittest.main()
