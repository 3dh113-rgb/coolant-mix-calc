#!/usr/bin/env python3
"""Tests for coolant_mix_calc."""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from coolant_mix_calc import main, mix_from_target, percent_from_volumes


class TestMix(unittest.TestCase):
    def test_target_5pct(self):
        c, w = mix_from_target(5.0, 100.0)
        self.assertAlmostEqual(c, 5.0)
        self.assertAlmostEqual(w, 95.0)

    def test_from_volumes(self):
        self.assertAlmostEqual(percent_from_volumes(5.0, 95.0), 5.0)

    def test_roundtrip(self):
        c, w = mix_from_target(8.0, 50.0)
        self.assertAlmostEqual(percent_from_volumes(c, w), 8.0)

    def test_bad_percent(self):
        with self.assertRaises(ValueError):
            mix_from_target(120.0, 10.0)

    def test_zero_total(self):
        with self.assertRaises(ValueError):
            percent_from_volumes(0.0, 0.0)


class TestCLI(unittest.TestCase):
    def test_target(self):
        self.assertEqual(main(["target", "--percent", "5", "--final-volume", "20"]), 0)

    def test_from_vol(self):
        self.assertEqual(
            main(["from-volumes", "--concentrate", "1", "--water", "19"]), 0
        )


if __name__ == "__main__":
    unittest.main()
