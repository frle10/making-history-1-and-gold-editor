import os
import tempfile
import unittest
from unittest import mock

import gamepaths


class ScenarioGame(unittest.TestCase):
    """Which game a scenario is for."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        games = {k: {**g, 'path': os.path.join(tmp.name, k)} for k, g in gamepaths.GAMES.items()}
        patch = mock.patch.object(gamepaths, 'GAMES', games)
        patch.start()
        self.addCleanup(patch.stop)

    def scenario(self, installed_in, templates=None):
        folder = os.path.join(gamepaths.scen_root(installed_in), 'Test')
        os.makedirs(folder)
        if templates is not None:
            with open(os.path.join(folder, 'sharedDataUnitTemplates.xml'), 'w', encoding='utf-8') as f:
                f.write(templates)
        return gamepaths.scenario_game(folder)

    def test_without_own_templates_it_belongs_to_its_folder(self):
        r = self.scenario('gold')
        self.assertEqual((r['game'], r['mismatch']), ('gold', False))

    def test_gold_property(self):
        r = self.scenario('gold', '<property name="nLandDefenseHitPercent" value="5"/>')
        self.assertEqual((r['game'], r['mismatch']), ('gold', False))

    def test_gold_unit_in_mh1(self):
        r = self.scenario('mh1', '<property name="strName" value="EarlyBombers"/>')
        self.assertEqual((r['game'], r['installed_in'], r['mismatch']), ('gold', 'mh1', True))

    def test_mh1_templates_in_gold(self):
        r = self.scenario('gold', '<property name="strName" value="Infantry"/>')
        self.assertEqual((r['game'], r['mismatch']), ('mh1', True))


if __name__ == '__main__':
    unittest.main()
