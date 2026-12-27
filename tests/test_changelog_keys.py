import copy
import os
import tempfile
import unittest

import changelog_keys

ENTRY = {
    'fecha': '2026-01-01',
    'traspasos': [{'de': 'Bavaria', 'a': 'Bohemia'}],
    'regiones_nuevas': [{'nombre': 'New', 'madre': 'Bavaria', 'equivale': 'Bavaria', 'mar': False}],
    'regiones_eliminadas': [{'nombre': 'Old', 'absorbida_por': 'Bohemia'}],
    'centros': {'nombre': [1.0, 2.0]},      # keyed by region name: a region may be called like a structural key
}


class ChangelogKeys(unittest.TestCase):
    def test_file_uses_english_keys(self):
        out = changelog_keys.to_file([copy.deepcopy(ENTRY)])[0]
        self.assertEqual(out['date'], '2026-01-01')
        self.assertEqual(out['transfers'], [{'from': 'Bavaria', 'to': 'Bohemia'}])
        self.assertEqual(out['deleted_regions'], [{'name': 'Old', 'absorbed_by': 'Bohemia'}])

    def test_region_names_are_not_translated(self):
        self.assertEqual(changelog_keys.to_file([copy.deepcopy(ENTRY)])[0]['centers'], {'nombre': [1.0, 2.0]})

    def test_equivalences_state_their_base(self):
        self.assertEqual(changelog_keys.to_file([copy.deepcopy(ENTRY)])[0]['equivalence_base'], 'World')

    def test_reads_old_spanish_changelogs(self):
        self.assertEqual(changelog_keys.to_internal([copy.deepcopy(ENTRY)]), [ENTRY])

    def test_dump_and_load(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'changelog.json')
            self.assertEqual(changelog_keys.load(path), [])
            changelog_keys.dump([copy.deepcopy(ENTRY)], path)
            self.assertEqual(changelog_keys.load(path), [{**ENTRY, 'base_equivalencias': 'World'}])


if __name__ == '__main__':
    unittest.main()
