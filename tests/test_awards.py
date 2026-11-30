import json
import struct
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import awards
import challenges as ch
import featurelib as fl
import savedit


def sample(ids):
    rows = [{'$type': 'record', ch.K_ID: {'$data': hex(i)}, ch.K_DONE: False,
             ch.K_PARAM: {'$type': 'pending'}} for i in ids]
    sets = [{ch.K_SETID: {'$data': hex(awards.SET_ID)}, ch.K_LIST: rows}]
    section = json.dumps({fl.CODE: {fl.key(ch.SEC): {ch.K_SETS: sets}}}, separators=(',', ':')).encode()
    return (struct.pack('<4sIII', b'JSAV', 3, 1, 0) +
            struct.pack('<IIIII', ch.SEC, 0, 0, 36, len(section)) + section + b']\r\n}')


class AwardTests(unittest.TestCase):
    def test_single_and_all_by_id_even_when_reordered(self):
        original = sample(reversed(awards.NAMES))
        ids = [row['id'] for row in awards.read(original)]
        for selected in (ids[:1], ids):
            edits = {'completion': {'awards': {'ids': selected}}}
            result, changes = savedit.apply(original, edits)
            self.assertEqual(len(changes), len(selected))
            self.assertEqual([r['id'] for r in awards.read(result) if r['done']], selected)
            self.assertEqual(savedit.apply(result, edits), (result, []))

    def test_unknown_layout_or_id(self):
        with self.assertRaises(fl.FeatureError):
            awards.read(sample(list(awards.NAMES)[1:]))
        with self.assertRaises(fl.FeatureError):
            awards.apply(sample(awards.NAMES), {'ids': ['ffffffff']})
