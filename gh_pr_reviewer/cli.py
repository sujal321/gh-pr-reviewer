"""CLI interface for gh-pr-reviewer."""

import argparse
import os
import sys
from typing import Optional

import requests


def get_pr_diff(repo: str, pr_number: int, token: Optional[str] = None) -> str:
    """Fetch the diff for a pull request."""
    headers = {"Accept": "application/vnd.github.v3.diff"}
    if token:
        headers["Authorization"] = f"token {token}"
    
    url = f"https://api.github.com/repos/{repo}/pulls/{pr_number}"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.text


def review_pr(repo: str, pr_number: int, verbose: bool = False) -> None:
    """Review a pull request."""
    token = os.environ.get("GH_TOKEN")
    
    if verbose:
        print(f"Fetching PR #{pr_number} from {repo}...")
    
    try:
        diff = get_pr_diff(repo, pr_number, token)
        
        if verbose:
            print(f"Retrieved {len(diff)} bytes of diff content")
        
        lines = diff.split("\n")
        additions = sum(1 for line in lines if line.startswith("+"))
        deletions = sum(1 for line in lines if line.startswith("-"))
        files = len([l for l in lines if l.startswith("diff --git")])
        
        print(f"\n--- PR Review Summary ---")
        print(f"Files changed: {files}")
        print(f"Lines added: {additions}")
        print(f"Lines deleted: {deletions}")
        print(f"\nNote: AI review requires OpenAI API key configuration.")
        print("Set GITHUB_MODELS_API_KEY env var to enable AI analysis.")
        
    except requests.exceptions.HTTPError as e:
        print(f"Error fetching PR: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="AI-powered GitHub PR Reviewer"
    )
    parser.add_argument(
        "command",
        choices=["review"],
        help="Command to execute"
    )
    parser.add_argument(
        "--repo",
        required=True,
        help="Repository in format 'owner/repo'"
    )
    parser.add_argument(
        "--pr",
        type=int,
        required=True,
        help="Pull request number"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    
    args = parser.parse_args()
    
    if args.command == "review":
        review_pr(args.repo, args.pr, args.verbose)


if __name__ == "__main__":
    main()
