#!/usr/bin/env python3
"""Check the basic status of a public GitHub bounty issue."""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request

ISSUE_URL = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/issues/([1-9][0-9]*)/?$")


def get_json(path):
    request = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "bountyproof-lite/0.1"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.load(response)


def check(url, fetch=get_json):
    match = ISSUE_URL.fullmatch(url.strip())
    if not match:
        raise ValueError("Expected https://github.com/owner/repo/issues/123")
    owner, repo, number = match.groups()
    base = f"/repos/{owner}/{repo}"
    metadata = fetch(base)
    issue = fetch(f"{base}/issues/{number}")
    if "pull_request" in issue:
        raise ValueError("This URL identifies a pull request, not an issue")
    reasons = []
    if metadata.get("archived"):
        reasons.append("repository_archived")
    if issue.get("state") != "open":
        reasons.append("issue_not_open")
    if issue.get("assignee") or issue.get("assignees"):
        reasons.append("issue_assigned")
    return {
        "issue": url.strip(),
        "repository_archived": bool(metadata.get("archived")),
        "issue_state": issue.get("state"),
        "assigned": bool(issue.get("assignee") or issue.get("assignees")),
        "review_before_work": bool(reasons),
        "reasons": reasons,
        "scope": "Basic GitHub status only; funding, competition and payout eligibility are not checked.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue_url", help="Public GitHub issue URL")
    parser.add_argument("--compact", action="store_true", help="Print one-line JSON for GitHub Actions")
    args = parser.parse_args(argv)
    try:
        print(json.dumps(check(args.issue_url), separators=(",", ":") if args.compact else None,
                         indent=None if args.compact else 2))
    except (ValueError, urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as exc:
        print(f"BountyProof Lite: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
