"""Unit tests that need neither the game nor its files. Run: python -m unittest discover -s tests -t ."""
import os
import sys
import tempfile

# before any tool is imported: gamepaths reads and writes its settings in MH_ROOT
_root = tempfile.TemporaryDirectory(prefix='mh_tests_')
os.environ['MH_ROOT'] = _root.name
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
