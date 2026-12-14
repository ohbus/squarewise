"""Reconcile Squarewise issues with Delivery using gh. Default to read-only."""

import argparse
import json
import os
import subprocess
from datetime import UTC, datetime, timedelta
from typing import TypedDict

REPO = "ohbus/squarewise"
PROJECT = "PVT_kwHOAMrO1s4BoZDK"
QUERY = """
query($endCursor: String) {
  repository(owner: "ohbus", name: "squarewise") {
    issues(first: 100, after: $endCursor) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number state closedAt
        projectItems(first: 100, includeArchived: true) {
          nodes {
            id isArchived project { id }
            status: fieldValueByName(name: "Status") {
              ... on ProjectV2ItemFieldSingleSelectValue { name }
            }
          }
        }
      }
    }
  }
}
"""
FILTER = """
.data.repository.issues.nodes[] |
{number, state, closedAt, card: ([.projectItems.nodes[] |
select(.project.id == "PROJECT_ID") | {id, isArchived, status: .status.name}][0])}
""".replace("PROJECT_ID", PROJECT)


class Card(TypedDict):
    """Minimal fields of the existing Project 4 item."""

    id: str
    isArchived: bool
    status: str | None


class Issue(TypedDict):
    """Issue state and its optional Delivery card from the CLI query."""

    number: int
    state: str
    closedAt: str | None
    card: Card | None


def command(issue: Issue, now: datetime) -> list[str]:
    """Return one idempotent gh operation or no arguments for an unchanged issue."""
    card = issue["card"]
    if card is None:
        if issue["state"] == "OPEN":
            return ["item-add", "4", "--owner", "ohbus", "--url",
                    f"https://github.com/{REPO}/issues/{issue['number']}"]
        return []
    archive = ["item-archive", "4", "--owner", "ohbus", "--id", card["id"]]
    if card["isArchived"]:
        return [*archive, "--undo"] if issue["state"] == "OPEN" else []
    closed = issue["closedAt"]
    if (issue["state"] == "CLOSED" and card["status"] == "Done" and closed
            and datetime.fromisoformat(closed) <= now - timedelta(days=14)):
        return archive
    return []


def changes(now: datetime) -> dict[int, list[str]]:
    """Read all issue pages before changing any cards. Pull requests are excluded."""
    output = subprocess.check_output(["gh", "api", "graphql", "--paginate", "-f",
                                      f"query={QUERY}", "--jq", FILTER])
    pending: dict[int, list[str]] = {}
    for line in output.splitlines():
        issue: Issue = json.loads(line)
        if args := command(issue, now):
            pending[issue["number"]] = args
    return pending


def main() -> None:
    """Preview changes or apply them only from the trusted default-branch workflow."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    apply = parser.parse_args().apply
    if apply and os.getenv("GITHUB_WORKFLOW_REF") != f"{REPO}/.github/workflows/project-lifecycle.yml@refs/heads/master":
        raise SystemExit("writes require the trusted master workflow")
    now = datetime.now(UTC)
    pending = changes(now)
    if apply and pending:
        confirmed = changes(now)
        if pending != confirmed:
            raise SystemExit("Project changed during reconciliation. Retry with fresh state.")
    for number, args in pending.items():
        print(f"#{number}: gh project {' '.join(args)}")
        if apply:
            subprocess.run(["gh", "project", *args], check=True)


if __name__ == "__main__":
    main()
