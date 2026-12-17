import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

SRC = Path(__file__).resolve().parents[1] / 'real-skill-founder' / 'scripts'
sys.path.insert(0, str(SRC))
import rsf

class ReleaseRC7Test(unittest.TestCase):
    def github_response(self, value):
        return patch.object(rsf, 'build_opener', **{
            'return_value.open.return_value.__enter__.return_value.read.return_value': value
        })

    def test_api_response_shape_and_invalid_content(self):
        for body in (b'<html>provider-specific error</html>', b'\xff', b'[]', b'null'):
            with self.subTest(body=body), self.github_response(body):
                with self.assertRaises(rsf.Failure) as err:
                    rsf.api('/search/repositories')
                self.assertIn('Retry later', str(err.exception))
                self.assertNotIn('provider-specific', str(err.exception))
        with self.github_response(b'{"items":[]}'):
            self.assertEqual(rsf.api('/search/repositories'), {'items': []})

    def test_about_cli(self):
        raw = subprocess.check_output([sys.executable, str(SRC/'rsf.py'), 'about'])
        about = json.loads(raw)
        self.assertEqual(about['creator'], 'Amir Mirbagheri')
        self.assertEqual(about['creator_fa'], 'امیر میرباقری')
        self.assertEqual(about['version'], rsf.VERSION)

    def test_bad_first_provider_response_does_not_stop_pack(self):
        plan = {'capabilities': [
            {'capability': 'one', 'status': 'candidate-gap', 'search_query': 'one'},
            {'capability': 'two', 'status': 'candidate-gap', 'search_query': 'two'}
        ]}
        payloads = [rsf.Failure('GitHub returned an unreadable API response. Retry later.'), {'candidates': [], 'incomplete': False, 'skipped': []}]
        with patch.object(rsf, 'plan', return_value=plan), patch.object(rsf, 'inspect_candidates', side_effect=payloads):
            out = rsf.packs.build(rsf, 'design app', online=True)
        self.assertEqual([x['status'] for x in out['shortlist']], ['search failed', 'unreviewed'])

    def test_incomplete_search_results_do_not_end_other_shortlist_groups(self):
        plan = {'capabilities': [
            {'capability': 'one', 'status': 'candidate-gap', 'search_query': 'one'},
            {'capability': 'two', 'status': 'candidate-gap', 'search_query': 'two'}
        ]}
        payloads = [{'items': None}, {'items': []}]
        with patch.object(rsf, 'plan', return_value=plan), patch.object(rsf, 'api', side_effect=payloads):
            out = rsf.packs.build(rsf, 'design app', online=True)
        self.assertIn('Retry later', out['shortlist'][0]['reason'])
        self.assertEqual(out['shortlist'][1]['status'], 'unreviewed')
        self.assertEqual(out['shortlist'][1]['candidates'], [])

    def test_search_item_array_types_and_valid_empty_results(self):
        for result in ({}, {'items': {}}, {'items': None}, {'items': ['unexpected']}):
            with self.subTest(result=result), self.assertRaises(rsf.Failure):
                rsf.search_items(result)
        self.assertEqual(rsf.search_items({'items': []}), [])
