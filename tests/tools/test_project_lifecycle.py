"""Check Project lifecycle decisions without mutating GitHub."""

import os
import unittest
from datetime import UTC, datetime, timedelta
from unittest.mock import patch

from tools.ci.project_lifecycle import Card, Issue, command, gh_operation, main


class ProjectLifecycleTests(unittest.TestCase):
    """Cover existing cards, exact timing and the trusted workflow boundary."""

    def test_intake(self) -> None:
        """Restore archived cards and leave active statuses alone."""
        now = datetime.now(UTC)
        issue: Issue = {"id": "issue-id", "number": 92, "state": "OPEN", "closedAt": None, "card": None}
        self.assertEqual(command(issue, now), ["add", "issue-id"])
        card: Card = {"id": "item", "isArchived": False, "status": "In Review"}
        issue["card"] = card
        self.assertEqual(command(issue, now), [])
        card["isArchived"] = True
        self.assertEqual(command(issue, now), ["restore", "item"])

    def test_archive_boundary(self) -> None:
        """Archive only a still-closed Done issue at or past fourteen days."""
        now = datetime.now(UTC)
        card: Card = {"id": "item", "isArchived": False, "status": "Done"}
        issue: Issue = {"id": "issue-id", "number": 86, "state": "CLOSED", "closedAt": None, "card": card}
        for seconds in (-1, 0, 1):
            issue["closedAt"] = (now - timedelta(days=14, seconds=seconds)).isoformat()
            self.assertEqual(bool(command(issue, now)), seconds >= 0)
        card["isArchived"] = True
        self.assertFalse(command(issue, now))
        card["isArchived"] = False
        card["status"] = "In Review"
        self.assertFalse(command(issue, now))
        issue["card"] = None
        self.assertFalse(command(issue, now))

    def test_write_guard(self) -> None:
        """Refuse untrusted writes and recheck each card, even after an earlier write."""
        first = b'{"id":"issue-id","number":92,"state":"OPEN","closedAt":null,"card":null}'
        second = (b'{"id":"issue-id","number":86,"state":"CLOSED","closedAt":"2020-01-01T00:00:00Z",'
                  b'"card":{"id":"item","isArchived":false,"status":"Done"}}')
        with (patch("sys.argv", ["lifecycle", "--apply"]), patch.dict(os.environ, {}, clear=True),
              patch("subprocess.check_output", side_effect=[
                  first + b"\n" + second, first, second.replace(b"Done", b"In Review"),
              ]), patch("subprocess.run") as run, patch("builtins.print")):
            with self.assertRaisesRegex(SystemExit, "trusted"):
                main()
            os.environ["GITHUB_WORKFLOW_REF"] = "ohbus/squarewise/.github/workflows/project-lifecycle.yml@refs/heads/master"
            main()
            run.assert_called_once()
            self.assertEqual(run.call_args.args[0][0:3], ["gh", "api", "graphql"])

    def test_apply_confirmed_intake(self) -> None:
        """A missing open issue is added once. A second sweep has no work."""
        issue = b'{"id":"issue-id","number":92,"state":"OPEN","closedAt":null,"card":null}\n'
        added = issue.replace(b'"card":null', b'"card":{"id":"item","isArchived":false,"status":"Backlog"}')
        env = {"GITHUB_WORKFLOW_REF": "ohbus/squarewise/.github/workflows/project-lifecycle.yml@refs/heads/master"}
        with (patch.dict(os.environ, env), patch("sys.argv", ["lifecycle", "--apply"]),
              patch("subprocess.check_output", side_effect=[issue, issue, added]),
              patch("subprocess.run") as run, patch("builtins.print")):
            main()
            main()
            run.assert_called_once_with(gh_operation(["add", "issue-id"]), check=True)

    def test_graphql_mutations(self) -> None:
        """Use Project mutations for add, archive and restore operations."""
        for action, identifier, variable in (("add", "issue-id", "contentId"),
                                              ("archive", "item-id", "itemId"),
                                              ("restore", "item-id", "itemId")):
            operation = gh_operation([action, identifier])
            self.assertEqual(operation[:3], ["gh", "api", "graphql"])
            self.assertIn(f"{variable}={identifier}", operation)
            mutation_name = "unarchive" if action == "restore" else action
            self.assertIn(f"{mutation_name}ProjectV2", operation[4])
