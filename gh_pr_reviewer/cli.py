"""CLI interface for gh-pr-reviewer."""

import argparse
import os
import sys
from typing import Optional

import requests

from gh_pr_reviewer.ai_reviewer import AIReviewer


def get_pr_diff(repo: str, pr_number: int, token: Optional[str] = None) -> str:
    """Fetch the diff for a pull request."""
    headers = {"Accept": "application/vnd.github.v3.diff"}
    if token:
        headers["Authorization"] = f"token {token}"
    
    url = f"https://api.github.com/repos/{repo}/pulls/{pr_number}"
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.text


def review_pr(
    repo: str,
    pr_number: int,
    verbose: bool = False,
    model: Optional[str] = None
) -> None:
    """Review a pull request with AI assistance."""
    token = os.environ.get("GH_TOKEN")
    api_key = os.environ.get("GITHUB_MODELS_API_KEY")
    
    if verbose:
        print(f"Fetching PR #{pr_number} from {repo}...")
    
    try:
        diff = get_pr_diff(repo, pr_number, token)
        
        if verbose:
            print(f"Retrieved {len(diff)} bytes of diff content")
        
        ai_reviewer = AIReviewer(api_key=api_key, model=model or "gpt-4o")
        analysis = ai_reviewer.analyze_diff(diff)
        
        print(f"\n{'='*50}")
        print("PR REVIEW SUMMARY")
        print(f"{'='*50}")
        print(f"Repository: {repo}")
        print(f"Pull Request: #{pr_number}")
        print(f"AI Configured: {'Yes' if analysis.get('configured') else 'No'}")
        
        if "stats" in analysis:
            stats = analysis["stats"]
            print(f"\n--- Diff Statistics ---")
            print(f"Files changed: {stats.get('files', 0)}")
            print(f"Lines added: {stats.get('additions', 0)}")
            print(f"Lines deleted: {stats.get('deletions', 0)}")
        
        if "error" in analysis:
            print(f"\n--- Note ---")
            print(analysis["error"])
        
        print(f"{'='*50}\n")
        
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
    parser.add_argument(
        "--model",
        help="AI model to use for review"
    )
    
    args = parser.parse_args()
    
    if args.command == "review":
        review_pr(args.repo, args.pr, args.verbose, args.model)


if __name__ == "__main__":
    main()
