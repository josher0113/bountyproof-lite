import unittest

from bountyproof_lite import check


class LiteTests(unittest.TestCase):
    def test_open_active_issue(self):
        result = check("https://github.com/a/b/issues/2", lambda path: (
            {"archived": False} if path == "/repos/a/b" else
            {"state": "open", "assignee": None, "assignees": []}
        ))
        self.assertFalse(result["review_before_work"])

    def test_closed_archived_assigned_issue(self):
        result = check("https://github.com/a/b/issues/2", lambda path: (
            {"archived": True} if path == "/repos/a/b" else
            {"state": "closed", "assignee": {"login": "someone"}}
        ))
        self.assertEqual(result["reasons"], [
            "repository_archived", "issue_not_open", "issue_assigned"
        ])

    def test_invalid_url_and_pull_request(self):
        with self.assertRaises(ValueError):
            check("https://example.com/issue/1")
        with self.assertRaises(ValueError):
            check("https://github.com/a/b/issues/2", lambda path: (
                {"archived": False} if path == "/repos/a/b" else
                {"state": "open", "pull_request": {}}
            ))


if __name__ == "__main__":
    unittest.main()
