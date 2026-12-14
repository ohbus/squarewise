"""Reconcile Squarewise issues with Delivery using gh. Default to read-only."""

import argparse
import json
import os
import subprocess
from datetime import UTC, datetime, timedelta
from typing import TypedDict

REPO = "ohbus/squarewise"
PROJECT = "PVT_kwHOAMrO1s4BoZDK"
ADD_MUTATION = "mutation($projectId:ID!,$contentId:ID!){addProjectV2ItemById(input:{projectId:$projectId,contentId:$contentId}){item{id}}}"
ARCHIVE_MUTATION = "mutation($projectId:ID!,$itemId:ID!){archiveProjectV2Item(input:{projectId:$projectId,itemId:$itemId}){item{isArchived}}}"
RESTORE_MUTATION = "mutation($projectId:ID!,$itemId:ID!){unarchiveProjectV2Item(input:{projectId:$projectId,itemId:$itemId}){item{isArchived}}}"
SNAPSHOT = """
fragment Snapshot on Issue {
  id number state closedAt
  projectItems(first: 100, includeArchived: true) {
    nodes {
      id isArchived project { id }
      status: fieldValueByName(name: "Status") {
        ... on ProjectV2ItemFieldSingleSelectValue { name }
      }
    }
  }
}
"""
QUERY = """
query($endCursor: String) {
  repository(owner: "ohbus", name: "squarewise") {
    issues(first: 100, after: $endCursor) {
      pageInfo { hasNextPage endCursor }
      nodes { ...Snapshot }
    }
  }
}
""" + SNAPSHOT
CURRENT = """
query($number: Int!) {
  repository(owner: "ohbus", name: "squarewise") {
    issue(number: $number) { ...Snapshot }
  }
}
""" + SNAPSHOT
FILTER = """
{id, number, state, closedAt, card: ([.projectItems.nodes[] |
select(.project.id == "PROJECT_ID") | {id, isArchived, status: .status.name}][0])}
""".replace("PROJECT_ID", PROJECT)


class Card(TypedDict):
    """Minimal fields of the existing Project 4 item."""

    id: str
    isArchived: bool
    status: str | None


class Issue(TypedDict):
    """Issue state and its optional Delivery card from the CLI query."""

    id: str
    number: int
    state: str
    closedAt: str | None
    card: Card | None


def command(issue: Issue, now: datetime) -> list[str]:
    """Return one idempotent gh operation or no arguments for an unchanged issue."""
    card = issue["card"]
    if card is None:
        if issue["state"] == "OPEN":
            return ["add", issue["id"]]
        return []
    archive = ["archive", card["id"]]
    if card["isArchived"]:
        return ["restore", card["id"]] if issue["state"] == "OPEN" else []
    closed = issue["closedAt"]
    if (issue["state"] == "CLOSED" and card["status"] == "Done" and closed
            and datetime.fromisoformat(closed) <= now - timedelta(days=14)):
        return archive
    return []


def gh_operation(args: list[str]) -> list[str]:
    """Build a Project mutation without gh project scope discovery."""
    mutation = {"add": (ADD_MUTATION, "contentId"),
                "archive": (ARCHIVE_MUTATION, "itemId"),
                "restore": (RESTORE_MUTATION, "itemId")}[args[0]]
    return ["gh", "api", "graphql", "-f", f"query={mutation[0]}", "-f",
            f"projectId={PROJECT}", "-f", f"{mutation[1]}={args[1]}"]


def changes(now: datetime) -> dict[int, list[str]]:
    """Read all issue pages before changing any cards. Pull requests are excluded."""
    output = subprocess.check_output(["gh", "api", "graphql", "--paginate", "-f",
                                      f"query={QUERY}", "--jq", ".data.repository.issues.nodes[] | " + FILTER])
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
    for number, args in changes(now).items():
        if apply:
            current: Issue = json.loads(subprocess.check_output([
                "gh", "api", "graphql", "-f", f"query={CURRENT}", "-F", f"number={number}",
                "--jq", ".data.repository.issue | " + FILTER,
            ]))
            if current["number"] != number or command(current, now) != args:
                print(f"Skipping #{number} because its state changed")
                continue
        print(f"#{number}: Project {args[0]} mutation")
        if apply:
            subprocess.run(gh_operation(args), check=True)


if __name__ == "__main__":
    main()
