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


AUDIT = """
query($endCursor: String) {
  repository(owner: "ohbus", name: "squarewise") {
    issues(states: OPEN, first: 50, after: $endCursor) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number body issueType { name }
        labels(first: 100) { nodes { name } }
        assignees { totalCount }
        closedByPullRequestsReferences(first: 100) { nodes { state isDraft } }
        projectItems(first: 100, includeArchived: true) {
          nodes {
            project { id }
            isArchived
            status: fieldValueByName(name: "Status") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
            priority: fieldValueByName(name: "Priority") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
            size: fieldValueByName(name: "Size") { ... on ProjectV2ItemFieldSingleSelectValue { name } }
            work: fieldValueByName(name: "Workstream") { ... on ProjectV2ItemFieldMultiSelectValue { options { name } } }
            iteration: fieldValueByName(name: "Iteration") { ... on ProjectV2ItemFieldIterationValue { title } }
            target: fieldValueByName(name: "Target Date") { ... on ProjectV2ItemFieldDateValue { date } }
          }
        }
      }
    }
  }
}
"""
AUDIT_FILTER = """
.data.repository.issues.nodes[] |
{number, notes: (.body | split("## Contributor notes") | .[1] // ""),
 kind: .issueType.name, labels: [.labels.nodes[].name | select(startswith("type:"))],
 assigned: (.assignees.totalCount > 0),
 review: any(.closedByPullRequestsReferences.nodes[]; .state == "OPEN" and (.isDraft | not)),
 cards: [.projectItems.nodes[] | select(.project.id == "PROJECT_ID" and (.isArchived | not)) |
 {status: .status.name, priority: .priority.name, size: .size.name,
 work: [.work.options[]?.name], iteration: .iteration.title, target: .target.date}]}
""".replace("PROJECT_ID", PROJECT)


class DeliveryCard(TypedDict):
    """Active Delivery fields projected by the audit query."""

    status: str | None
    priority: str | None
    size: str | None
    work: list[str]
    iteration: str | None
    target: str | None


class DeliveryIssue(TypedDict):
    """Open issue metadata needed for field checks."""

    number: int
    notes: str
    kind: str | None
    labels: list[str]
    assigned: bool
    review: bool
    cards: list[DeliveryCard]


def violations(issue: DeliveryIssue) -> list[str]:
    """Return field names only, keeping issue-controlled content out of summaries."""
    errors: list[str] = []
    kinds = {"type:task": "Task", "type:docs": "Task", "type:epic": "Task",
             "type:accessibility": "Feature",
             "type:bug": "Bug", "type:feature": "Feature"}
    labels = issue["labels"]
    if len(labels) != 1 or not issue["kind"] or kinds.get(labels[0]) != issue["kind"]:
        errors.append("native type / type label")
    if len(issue["cards"]) != 1:
        return [*errors, "expected one active Delivery card"]
    card = issue["cards"][0]
    status = card["status"]
    if status not in ("Backlog", "Ready", "In Progress", "In Review"):
        errors.append("Status")
    if card["priority"] not in ("P0", "P1", "P2", "P3"):
        errors.append("Priority")
    if card["size"] not in ("XS", "S", "M", "L"):
        errors.append("Size")
    if not card["work"]:
        errors.append("Workstream")
    if status in ("In Progress", "In Review") and not issue["assigned"]:
        errors.append("Assignee")
    notes = issue["notes"].splitlines()
    unscheduled = any(line.startswith("Unscheduled.") for line in notes)
    if bool(card["iteration"]) != bool(card["target"]) or bool(card["target"]) == unscheduled:
        errors.append("Iteration / Target Date")
    report = any(line.startswith("Review report: ") and line.removeprefix("Review report: ").strip() for line in notes)
    if status == "In Review" and not (issue["review"] or report):
        errors.append("review evidence / Status")
    return errors


def audit() -> None:
    """Check all open issues read-only and fail after reporting every discrepancy."""
    output = subprocess.check_output(["gh", "api", "graphql", "--paginate", "-f",
                                      f"query={AUDIT}", "--jq", AUDIT_FILTER])
    findings: list[str] = []
    for line in output.splitlines():
        issue: DeliveryIssue = json.loads(line)
        if errors := violations(issue):
            findings.append(f"- #{issue['number']} — {', '.join(errors)}")
    summary = "\n".join(findings) or f"Delivery audit passed for {len(output.splitlines())} open issues."
    print(summary)
    if path := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(path, "a", encoding="utf-8") as stream:
            print(summary, file=stream)
    if findings:
        raise SystemExit(1)


def main() -> None:
    """Preview changes or apply them only from the trusted default-branch workflow."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--audit", action="store_true")
    options = parser.parse_args()
    if options.audit:
        audit()
        return
    apply = options.apply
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
