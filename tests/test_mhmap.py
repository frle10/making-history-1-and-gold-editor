import os
import tempfile
import unittest
from unittest import mock

import mhmap


def small_map():
    """Two land regions sharing a border, and a sea."""
    square = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    regions = [mhmap.Region(0, 'Ñuble'.encode('latin1'), 1, 5, 5, 0, 0.5, 0.5, 0, [1], square),
               mhmap.Region(1, b'Island', 2, 6, 6, 2, 1.5, 0.5, 0, [0], square),
               mhmap.Region(2, b'Sea', 0, 7, 7, 1, 2.5, 0.5, 0, [], [])]
    borders = [mhmap.Border(0, [(1, [(1.0, 0.0), (1.0, 1.0)])], [(1.0, 0.5)], (0, 1))]
    table = [mhmap.BorderIndexRow(0, 0, [(1, 0)]), mhmap.BorderIndexRow(1, 0, [(0, 0)]), mhmap.BorderIndexRow(2, 0, [])]
    vertices = [(x, y, 0.0, 0.0, 0.0, 1.0) for x, y in square]
    shapes = [mhmap.Shape(i, 0, vertices, [0, 1, 2, 0, 2, 3]) for i in range(3)]
    return {'regions': regions, 'borders': borders, 'border_table': table, 'shapes': shapes,
            'shape_table': [mhmap.ShapeIndexRow(i, i, i, i) for i in range(3)]}


def contents(folder):
    out = {}
    for name in os.listdir(folder):
        with open(os.path.join(folder, name), 'rb') as f:
            out[name] = f.read()
    return out


class MapFiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = tmp.name

    def test_save_and_load(self):
        m = small_map()
        mhmap.save_map(m, self.folder)
        self.assertEqual(sorted(os.listdir(self.folder)), sorted(mhmap.FILES))      # no temporary files left
        loaded = mhmap.load_map(self.folder)
        self.assertEqual(loaded, m)
        self.assertEqual(loaded['regions'][0].name, 'Ñuble')
        self.assertEqual(mhmap.encode_map(loaded), contents(self.folder))

    def test_map_without_regions(self):
        m = dict.fromkeys(('regions', 'borders', 'border_table', 'shapes', 'shape_table'), [])
        mhmap.save_map(m, self.folder)
        self.assertEqual(mhmap.load_map(self.folder), m)

    def test_sea_flag_is_corrected(self):
        """The game crashes on a sea region without flag 1, or a land region with it."""
        regions = small_map()['regions']
        regions[0].u_flag, regions[2].u_flag = 1, 0
        self.assertEqual([r.u_flag for r in mhmap.read_regions_bin(mhmap.write_regions_bin(regions))], [0, 2, 1])

    def test_leftover_bytes_are_an_error(self):
        with self.assertRaises(ValueError):
            mhmap.read_regions_bin(mhmap.write_regions_bin(small_map()['regions']) + b'\0')

    def test_failed_save_keeps_the_old_map(self):
        mhmap.save_map(small_map(), self.folder)
        before = contents(self.folder)
        changed, replace, calls = small_map(), os.replace, []
        for r in changed['regions']:
            r.cx += 1

        def fail_on_second(src, dst):
            calls.append(dst)
            if len(calls) == 2:
                raise OSError('disk full')
            replace(src, dst)
        with mock.patch('os.replace', fail_on_second), self.assertRaises(OSError):
            mhmap.save_map(changed, self.folder)
        self.assertEqual(contents(self.folder), before)


if __name__ == '__main__':
    unittest.main()
