# SPDX-License-Identifier: GPL-3.0-only
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import jw


class Protocol(unittest.TestCase):
    def test_frames(self):
        for n in [*range(24), 127, 512, 589]:
            raw = bytes(i*239 % 256 for i in range(n))
            encoded = jw.pack(raw)
            self.assertTrue(all(x < 128 for x in encoded))
            self.assertEqual(jw.unpack(encoded), raw)

    def test_notes(self):
        self.assertEqual(jw.check_pattern(dict(steps=1, notes=[[0, 96, 60, 99]])),
                         [[0, 96, 60, 99, 0, 1]])
        for row in ([96, 24, 60, 99], [0, 11, 67, 99], [0, 96, 128, 80],
                    [0, 48, 48, 0], [0, 24, 64, 99, 1, 5]):
            with self.assertRaises(SystemExit):
                jw.check_pattern(dict(steps=1, notes=[row]))


if __name__ == '__main__':
    unittest.main()
