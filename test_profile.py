from pathlib import Path
import unittest

class Profile(unittest.TestCase):
    def test_featured_links(self):
        text = Path("README.md").read_text()
        self.assertNotIn("github.com/Ajayprakashk7/TheCouponsPort", text)
        self.assertIn("MySQL 8", text.split("Retail DB")[1].split("→")[0])
