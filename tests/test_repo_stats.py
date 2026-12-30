"""Run from the repository root with python -m unittest discover -s tests."""
import unittest

from examples.repo_stats import summarize


class RepoStatsTests(unittest.TestCase):
    def test_file_types(self):
        files = ['src/main.py', 'tests/APP.PY', 'docs/page.html', 'LICENSE', '']
        self.assertEqual(summarize(files), {'.py': 2, '.html': 1, '(uzantısız)': 1})

    def test_empty_repository(self):
        self.assertEqual(summarize([]), {})


if __name__ == '__main__':
    unittest.main()
