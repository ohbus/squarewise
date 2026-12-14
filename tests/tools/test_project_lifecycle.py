"""Check Project lifecycle decisions without mutating GitHub."""

import os
import unittest
from datetime import UTC, datetime, timedelta
from unittest.mock import patch

from tools.ci.project_lifecycle import Card, Issue, command, main


class ProjectLifecycleTests(unittest.TestCase):
    """Cover existing cards, exact timing and the trusted workflow boundary."""

    def test_intake(self) -> None:
        """Restore archived cards and leave active statuses alone."""
        now = datetime.now(UTC)
        issue: Issue = {"number": 92, "state": "OPEN", "closedAt": None, "card": None}
        self.assertEqual(command(issue, now)[-1], "https://github.com/ohbus/squarewise/issues/92")
        card: Card = {"id": "item", "isArchived": False, "status": "In Review"}
        issue["card"] = card
        self.assertEqual(command(issue, now), [])
        card["isArchived"] = True
        self.assertEqual(command(issue, now)[-2:], ["item", "--undo"])

    def test_archive_boundary(self) -> None:
        """Archive only a still-closed Done issue at or past fourteen days."""
        now = datetime.now(UTC)
        card: Card = {"id": "item", "isArchived": False, "status": "Done"}
        issue: Issue = {"number": 86, "state": "CLOSED", "closedAt": None, "card": card}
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
        first = b'{"number":92,"state":"OPEN","closedAt":null,"card":null}'
        second = (b'{"number":86,"state":"CLOSED","closedAt":"2020-01-01T00:00:00Z",'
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
            self.assertEqual(run.call_args.args[0][2], "item-add")

    def test_apply_confirmed_intake(self) -> None:
        """A missing open issue is added once. A second sweep has no work."""
        issue = b'{"number":92,"state":"OPEN","closedAt":null,"card":null}\n'
        added = issue.replace(b'"card":null', b'"card":{"id":"item","isArchived":false,"status":"Backlog"}')
        env = {"GITHUB_WORKFLOW_REF": "ohbus/squarewise/.github/workflows/project-lifecycle.yml@refs/heads/master"}
        with (patch.dict(os.environ, env), patch("sys.argv", ["lifecycle", "--apply"]),
              patch("subprocess.check_output", side_effect=[issue, issue, added]),
              patch("subprocess.run") as run, patch("builtins.print")):
            main()
            main()
            run.assert_called_once_with(
                ["gh", "project", "item-add", "4", "--owner", "ohbus", "--url",
                 "https://github.com/ohbus/squarewise/issues/92"], check=True,
            )
