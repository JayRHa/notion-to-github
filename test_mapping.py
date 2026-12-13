import json
from pathlib import Path
import unittest
from unittest.mock import patch
from subprocess import CompletedProcess
from notion_to_github import create_issue
from notion_to_github import apply_mapping, interpret_status


class MappingTest(unittest.TestCase):
    @patch("notion_to_github.gh")
    def test_created_issue_belongs_to_target(self, gh):
        url = "https://github.com/example/project/issues/42"
        gh.return_value = CompletedProcess([], 0, url + "\n", "warning")
        self.assertEqual(create_issue("example/project", "sample", "body", [], []), url)
        with self.assertRaises(SystemExit):
            create_issue("example/other", "sample", "body", [], [])
        self.assertEqual(gh.call_count, 2)

    def test_sample(self):
        props = json.loads(Path("example-page.json").read_text())
        mapping = json.loads(Path("mapping.json").read_text())
        labels, owners, close, reason, fields = apply_mapping(mapping, props)
        self.assertEqual((labels, owners, close, reason, fields),
                         (["bug"], [], True, "completed", {"Priority": "High"}))
        props["status"]["status"]["name"] = "In progress"
        self.assertFalse(apply_mapping(mapping, props)[2])
        self.assertEqual(interpret_status("Not planned"), ("closed", "not planned"))
