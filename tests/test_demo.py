import unittest
import json
from src.demo import BASE, distance_km, ring_bounds, summarize
class Tests(unittest.TestCase):
    def test_distance(self):
        self.assertAlmostEqual(distance_km([0,0],[1,0]),111.195,places=3)
        self.assertEqual(distance_km([4,5],[4,5]),0)
    def test_invalid(self):
        for p in [[0,91],[float("nan"),1],[1,2,3]]:
            with self.assertRaises(ValueError): distance_km(p,[0,0])
    def test_ring(self):
        self.assertEqual(ring_bounds([[0,0],[1,0],[1,1],[0,0]]),[0,0,1,1])
        with self.assertRaises(ValueError): ring_bounds([[0,0],[1,1],[2,2],[0,0]])
        with self.assertRaises(ValueError): ring_bounds([[0,0],[1,0],[1,1],[0,1]])
    def test_sample(self):
        self.assertEqual(len(summarize(json.loads((BASE/"data"/"sample.geojson").read_text(encoding="utf-8")))),3)
