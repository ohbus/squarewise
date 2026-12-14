"""Render issue-specific sections from standard OpenSpec Markdown artifacts."""

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

BEGIN = "<!-- openspec:begin -->"
END = "<!-- openspec:end -->"
REPO = "ohbus/squarewise"


def digest(content: str) -> str:
    """Hash the exact generated Markdown, including whitespace."""
    return hashlib.sha256(content.encode()).hexdigest()


def synchronize(body: str, content: str) -> str:
    """Replace one intact marked region, preserving both surrounding slices."""
    if body.count(BEGIN) != 1 or body.count(END) != 1 or BEGIN in content or END in content:
        raise ValueError("missing, duplicate or nested markers")
    before, region = body.split(BEGIN)
    old, after = region.split(END)
    if old.strip():
        match = re.fullmatch(r"\n<!-- sha256:([a-f0-9]{64}) -->\n(.*)\n", old, re.S)
        if not match or digest(match[2]) != match[1]:
            raise ValueError("generated section edited manually")
    return f"{before}{BEGIN}\n<!-- sha256:{digest(content)} -->\n{content}\n{END}{after}"


def migrate(number: int, body: str) -> str:
    """Seed markers only for unchanged, reviewed pre-migration projections."""
    if BEGIN in body or END in body:
        return body
    snapshots: dict[str, str] = json.loads(Path(__file__).with_name("legacy-issue-digests.json").read_text())
    if snapshots.get(str(number)) != digest(body):
        raise ValueError("unmarked body differs from migration snapshot")
    objective = section(body, "## Objective", "## ")
    return f"# Objective\n\n{objective}\n\n{BEGIN}\n{END}\n\n## Contributor notes\n"


def section(source: str, heading: str, stop: str) -> str:
    """Extract a required nonempty section up to the next peer heading."""
    match = re.search(rf"^{heading}$", source, re.M)
    if not match:
        raise ValueError(f"missing {heading}")
    value = re.split(rf"^{stop}", source[match.end():], maxsplit=1, flags=re.M)[0].strip()
    if not value:
        raise ValueError(f"empty {heading}")
    return value


def render(change: Path, tasks: str, number: int) -> str:
    """Project one issue, including its own scenarios in shared changes."""
    design = (change / "design.md").read_text()
    boundaries = section(design, f"## #{number}", "## ")
    risk = section(design, "## Risk, compatibility and rollback", "## ")
    specs = "\n".join(p.read_text() for p in sorted(change.glob("specs/**/spec.md")))
    requirement = section(specs, f"### Requirement: #{number} .+", "### Requirement: ")
    if "SHALL" not in requirement or "#### Scenario:" not in requirement:
        raise ValueError("missing requirement or scenario")
    acceptance = section(tasks, "### Acceptance criteria", "### ")
    if not re.search(r"^- \[[ xX]\] \S", acceptance, re.M):
        raise ValueError("missing acceptance checklist")
    sections = {
        "Requirements and scenarios": requirement,
        "Design and implementation boundaries": boundaries,
        "Dependencies": section(tasks, "### Dependencies", "### "),
        "Owned paths": section(tasks, "### Owned paths", "### "),
        "Validation commands": section(tasks, "### Validation commands", "### "),
        "Required evidence": "Attach sanitized command output, environment, commit SHA, limitations and reviewed artifacts to the issue or PR. Keep credentials, private paths and personal data out of reports.",
        "Risk, compatibility and rollback": risk,
        "OpenSpec references": f"[{change.name}](https://github.com/{REPO}/tree/master/{change.as_posix()})",
    }
    details = [f"<details>\n<summary>{title}</summary>\n\n{text}\n\n</details>" for title, text in sections.items()]
    return "\n\n".join([f"## Acceptance criteria\n\n{acceptance}", *details])


def projections(root: Path = Path("openspec/changes"), *, pr_body: str | None = None) -> dict[int, str]:
    """Discover active and archived issue mappings, rejecting ambiguous ownership."""
    result: dict[int, str] = {}
    visible = re.sub(r"<!--.*?-->", "", pr_body or "", flags=re.S)
    references = set(re.findall(r"(?i)\b(?:refs|closes)\s+#([1-9]\d*)\b", visible))
    linked = False
    for path in sorted(root.glob("**/tasks.md")):
        tasks = path.read_text()
        matches = list(re.finditer(r"^## #([1-9]\d*) .+$", tasks, re.M))
        if not matches and "archive" not in path.parts:
            raise ValueError(f"{path} lacks issue mapping")
        for index, match in enumerate(matches):
            number = int(match[1])
            change = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.parent.name)
            if match[1] in references and re.search(rf"(?<![\w-]){re.escape(change)}(?![\w-])", visible):
                linked = True
            if number in result:
                raise ValueError(f"duplicate mapping #{number}")
            end = matches[index + 1].start() if index + 1 < len(matches) else len(tasks)
            result[number] = render(path.parent, tasks[match.end():end], number)
    if not result:
        raise ValueError("no issue mappings")
    if pr_body is not None and not linked:
        raise ValueError("PR body must include Refs #123 or Closes #123 and the corresponding OpenSpec change")
    return result


def trusted() -> bool:
    """Allow writes only in the default-branch publisher for this repository."""
    return (
        os.getenv("GITHUB_REPOSITORY") == REPO
        and os.getenv("GITHUB_REF") == "refs/heads/master"
        and os.getenv("GITHUB_EVENT_NAME") in {"push", "workflow_dispatch"}
        and os.getenv("GITHUB_WORKFLOW_REF") == f"{REPO}/.github/workflows/openspec-publish.yml@refs/heads/master"
    )


def read_issue(endpoint: str) -> str:
    """Read only issue text and reject pull requests sharing the number space."""
    return subprocess.check_output(
        ["gh", "api", endpoint, "--jq", 'if .pull_request then error("PR") else .body // "" end'],
    ).decode().removesuffix("\n")


def main() -> None:
    """Validate locally, preview Markdown, or reconcile marked GitHub bodies."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["validate", "preview", "publish", "reconcile"])
    operation = parser.parse_args().operation
    write = operation in {"publish", "reconcile"}
    if write and not trusted():
        raise SystemExit("writes require the trusted master workflow")
    failed = False
    rendered = projections(pr_body=os.getenv("OPENSPEC_PR_BODY") if operation == "preview" else None)
    if operation != "validate":
        accepted = subprocess.check_output([
            "gh", "api", "--paginate", f"repos/{REPO}/issues?labels=openspec&state=open&per_page=100",
            "--jq", ".[] | select(.pull_request == null) | .number",
        ], text=True)
        missing = set(map(int, accepted.split())) - rendered.keys()
        if missing:
            raise SystemExit(f"Unmapped accepted issues: {sorted(missing)}")
    for number, content in rendered.items():
        if operation == "validate":
            continue
        endpoint = f"repos/{REPO}/issues/{number}"
        try:
            body = read_issue(endpoint)
            updated = synchronize(migrate(number, body), content)
            if updated == body:
                continue
            if not write:
                print(f"## Preview #{number}\n\n{content}")
                continue
            if read_issue(endpoint) != body:
                raise ValueError("issue changed since read")
            subprocess.run(["gh", "api", endpoint, "-X", "PATCH", "--input", "-", "--silent"],
                           input=json.dumps({"body": updated}), text=True, check=True)
            print(f"Updated #{number}")
        except (ValueError, subprocess.CalledProcessError) as error:
            print(f"Conflict #{number}: {error}")
            failed = True
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
