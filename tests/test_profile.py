"""Check the boundary between model output and deterministic ranking."""
import json
import unittest
from types import SimpleNamespace
from src.main import ROOT, interpret_request, validate_profile
from src.recommender import load_songs, recommend_songs


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.songs = load_songs(ROOT / 'data' / 'songs.csv')
        self.profile = {'genre': 'lofi', 'mood': 'chill', 'energy': 0.4}

    def test_valid_profile_drives_original_ranking(self):
        profile = validate_profile(self.profile, self.songs)
        self.assertEqual(recommend_songs(profile, self.songs)[0][0]['title'], 'Midnight Coding')

    def test_rejects_invalid_model_fields(self):
        for patch in ({'genre': 'invented'}, {'mood': 'invented'}, {'energy': -1}, {'energy': 2}, {'energy': True}, {'energy': float('nan')}, {'extra': 'secret'}):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                validate_profile(self.profile | patch, self.songs)

    def test_model_profile_is_validated_before_ranking(self):
        client = SimpleNamespace(models=SimpleNamespace(generate_content=lambda **kw: SimpleNamespace(text=json.dumps(self.profile))))
        self.assertEqual(interpret_request('quiet music for reading', self.songs, client), self.profile)

    def test_rejects_empty_request(self):
        with self.assertRaises(ValueError):
            interpret_request('', self.songs, None)

    def test_bad_json_is_not_accepted(self):
        client = SimpleNamespace(models=SimpleNamespace(generate_content=lambda **kw: SimpleNamespace(text='bad JSON')))
        with self.assertRaises(ValueError):
            interpret_request('music', self.songs, client)


if __name__ == '__main__':
    unittest.main()
