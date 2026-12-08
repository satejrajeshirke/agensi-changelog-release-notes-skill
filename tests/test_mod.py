import unittest
from scripts.mod import group_commits
class T(unittest.TestCase):
    def test_g(self): self.assertEqual(group_commits(["feat: add api", "fix: bug"])["feat"], ["feat: add api"])
