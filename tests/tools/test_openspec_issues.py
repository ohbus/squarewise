"""Regression tests for the issue publisher's content and trust boundaries."""

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.ci.openspec_issues import BEGIN, END, REPO, main, projections, synchronize, trusted, verify_review


class IssueTests(unittest.TestCase):
    """Cover shared changes, archival, conflict handling and permissions."""

    def test_review_evidence(self) -> None:
        """A new head, a comment or a template example cannot certify a PR."""
        head = "a" * 40
        evidence = f"Ponytail review - Ship - 0 comments - {head}"
        verify_review(f"Objective\r\n{evidence}\r\nRefs #33", head)
        for body in ("", evidence.replace(head, "b" * 40), evidence.replace("0 comments", "1 comment"),
                     f"<!-- {evidence} -->", f"```text\n{evidence}\n```", f"  ~~~\n{evidence}"):
            with self.assertRaises(ValueError):
                verify_review(body, head)

    def test_round_trip(self) -> None:
        """Repeated updates preserve notes byte for byte and reject edits."""
        body = f"# Objective\n\n{BEGIN}\n{END}\n\n## Contributor notes\n\n  evidence\n"
        first = synchronize(body, "original")
        self.assertEqual(first, synchronize(first, "original"))
        self.assertEqual(synchronize(first, "new"), synchronize(body, "new"))
        for bad in [first.replace("original", "edit"), first + END, "unmarked", first.replace(END, "")]:
            with self.assertRaises(ValueError):
                synchronize(bad, "new")

    def test_browser_line_endings(self) -> None:
        """A browser edit to notes can change newlines without changing the spec."""
        original = synchronize(f"Title\n{BEGIN}\n{END}\nNotes", "one\ntwo")
        edited = original.replace("\n", "\r\n") + " edited"
        self.assertEqual(synchronize(edited, "one\ntwo"), edited)
        self.assertTrue(synchronize(edited, "new").endswith("\r\nNotes edited"))
        with self.assertRaises(ValueError):
            synchronize(edited.replace("two", "three"), "new")

    def test_shared_archive(self) -> None:
        """An archived shared change retains separate criteria and updates links."""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            change = root / "example"
            spec = change / "specs/example/spec.md"
            spec.parent.mkdir(parents=True)
            spec.write_text("".join(
                f"### Requirement: #{n} Example\nIt SHALL work.\n#### Scenario: Check {n}\n"
                for n in (1, 2)
            ))
            spec.write_text(spec.read_text() + "### Requirement: #1 Additional\nIt MUST persist.\n#### Scenario: Another\n")
            (change / "design.md").write_text(
                "## #1\nFirst\n## #2\nSecond\n## Risk, compatibility and rollback\nRevert\n"
            )
            tasks = "".join(
                f"## #{n} Example\n### Dependencies\nNone\n### Owned paths\ndocs/\n"
                f"### Acceptance criteria\n- [ ] Verify {n}\n### Validation commands\nmake check\n"
                for n in (1, 2)
            )
            (change / "tasks.md").write_text(tasks)
            result = projections(root, pr_body="Refs #1, example")
            for body in ("", "Refs #3 example", "Refs #1 unrelated-example", "<!-- Refs #1 example -->", "\n```\nRefs #1 example\n```"):
                with self.assertRaisesRegex(ValueError, "PR body"):
                    projections(root, pr_body=body)
            self.assertEqual(set(result), {1, 2})
            self.assertIn("It MUST persist.", result[1])
            self.assertNotIn("It MUST persist.", result[2])
            self.assertIn("Verify 1", result[1])
            self.assertNotIn("Verify 2", result[1])
            (root / "archive").mkdir()
            archived = change.rename(root / "archive/2026-12-14-example")
            self.assertIn("archive/2026-12-14-example", projections(root, pr_body="Closes #2 example")[2])
            (archived / "tasks.md").write_text(tasks.replace("- [ ] Verify 1", ""))
            with self.assertRaises(ValueError):
                projections(root)

    def test_permissions(self) -> None:
        """A PR, fork, or non-default branch cannot enter the write path."""
        env = dict(GITHUB_REPOSITORY=REPO, GITHUB_REF="refs/heads/master", GITHUB_EVENT_NAME="push",
                   GITHUB_WORKFLOW_REF=f"{REPO}/.github/workflows/openspec-publish.yml@refs/heads/master")
        with patch.dict(os.environ, env, clear=True):
            self.assertTrue(trusted())
            for key, value in [("GITHUB_EVENT_NAME", "pull_request"), ("GITHUB_REPOSITORY", "fork/repo"),
                               ("GITHUB_REF", "refs/heads/topic")]:
                with patch.dict(os.environ, {key: value}):
                    self.assertFalse(trusted())

    def test_publish_only_body_and_detect_drift(self) -> None:
        """A trusted run patches only the body and refuses a concurrent edit."""
        body = f"Objective\n{BEGIN}\n{END}\nNotes"
        with (
            patch("sys.argv", ["publisher", "publish"]),
            patch("tools.ci.openspec_issues.trusted", return_value=True),
            patch("tools.ci.openspec_issues.projections", return_value={1: "criteria"}),
            patch("subprocess.check_output", return_value=json.dumps({"number": 1, "state": "open", "body": body})) as accepted,
            patch("tools.ci.openspec_issues.read_issue", return_value=body) as read,
            patch("subprocess.run") as send,
            patch("builtins.print"),
        ):
            main()
            updated = synchronize(body, "criteria")
            self.assertEqual(json.loads(send.call_args.kwargs["input"]), {"body": updated})
            accepted.return_value = "\n".join(json.dumps({"number": n, "state": "closed", "body": updated})
                                              for n in (1, 2))
            read.assert_called_once()
            main()
            read.assert_called_once()
            accepted.return_value = json.dumps({"number": 1, "state": "open", "body": body})
            read.return_value = body + " edit"
            with self.assertRaises(SystemExit):
                main()
            accepted.return_value = json.dumps({"number": 2, "state": "open", "body": body})
            with self.assertRaisesRegex(SystemExit, "Unmapped"):
                main()
            send.assert_called_once()
