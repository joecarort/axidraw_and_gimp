import unittest

from htacli import utils
from htacli.utils import load_config

# python -m unittest discover in top-level package dir

class HTAUtilsTestCase(unittest.TestCase):

    def test_load_config(self):
        config_filenames = ["test/assets/hta_custom_config.py", "test/assets/conf_without_suffix"]

        for filename in config_filenames:
            with self.subTest(filename=filename):
                result = load_config(filename)

                self.assertIsInstance(result, dict)
                self.assertIn("font_option", result.keys())
                self.assertEqual(result["font_option"], "EMSAllure")

