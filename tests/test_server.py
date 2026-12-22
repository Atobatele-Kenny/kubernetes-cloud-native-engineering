import unittest
import json
from app.server import response

class ServiceTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(response("/healthz")[0], 200)
    def test_readiness(self):
        self.assertEqual(response("/readyz")[0], 200)
    def test_root(self):
        self.assertEqual(json.loads(response("/")[2])["service"], "cloud-native-demo")
    def test_missing(self):
        self.assertEqual(response("/missing")[0], 404)
    def test_counter(self):
        before = int(response("/metrics")[2].split()[-1])
        response("/")
        self.assertEqual(int(response("/metrics")[2].split()[-1]), before + 1)
