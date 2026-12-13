import json
from pathlib import Path
import unittest
from notion_to_github import apply_mapping, interpret_status


class MappingTest(unittest.TestCase):
    def test_sample(self):
        props = json.loads(Path("example-page.json").read_text())
        mapping = json.loads(Path("mapping.json").read_text())
        labels, owners, close, reason, fields = apply_mapping(mapping, props)
        self.assertEqual((labels, owners, close, reason, fields),
                         (["bug"], [], True, "completed", {"Priority": "High"}))
        props["status"]["status"]["name"] = "In progress"
        self.assertFalse(apply_mapping(mapping, props)[2])
        self.assertEqual(interpret_status("Not planned"), ("closed", "not planned"))
