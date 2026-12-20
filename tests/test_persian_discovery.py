"""Public CLI regression checks for local Persian/Arabic planning."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / 'real-skill-founder' / 'scripts' / 'rsf.py'

class PersianDiscoveryTests(unittest.TestCase):
    def plan(self, description):
        output = subprocess.check_output([sys.executable, '-B', str(CLI), 'plan', description], text=True)
        return json.loads(output)

    def test_vowel_marks_in_media_keyword(self):
        self.assertEqual(self.plan('وِیدیو'), self.plan('ویدیو'))
        self.assertEqual(self.plan('وِیدیو')['domains'][0]['domain'], 'media')

    def test_elongated_vowel_marked_design_keyword(self):
        self.assertEqual(self.plan('طَــرّاحیِ'), self.plan('طراحی'))
        self.assertEqual(self.plan('طَــرّاحیِ')['domains'][0]['domain'], 'design')

    def test_combining_marks_and_tatweel_do_not_change_mixed_language_plan(self):
        self.assertEqual(self.plan('React وِیدیو گِيت‌هاب'), self.plan('React ویدیو گیت‌هاب'))

    def test_subwords_are_not_recognized(self):
        self.assertFalse(self.plan('پیش‌وِیدیویی')['domains'])

    def test_english_control(self):
        self.assertEqual(self.plan('video')['domains'][0]['domain'], 'media')

if __name__ == '__main__':
    unittest.main()
