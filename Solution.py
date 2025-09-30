import argparse
import requests
from datetime import datetime

API_URL_TEMPLATE="https://api.github.com/repos/{owner}/{repo}/issues"

def _format_date(iso_str: str) -> str:
    try:
        dt = datetime.datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.date().isoformat()
    except Exception:
        return iso_str

def fetch_issues(owner, repo):
    """
    Fetch and display open issues from a GitHub repository.
    
    Args:
        owner (str): GitHub username or organization name.
        repo (str): Repository name.
    
    Note:
        Candidates are expected to implement the following:
        - Make an HTTP GET request to the GitHub API for open issues.
        - Handle HTTP errors (e.g., repository not found).
        - Limit results to the first 20 issues.
        - Print each issue in the required format: 
          [#<number>] <title> (created at <date>)
    """
    # TODO: Implement API request, error handling, and output formatting
    url = API_URL_TEMPLATE.format(owner=owner, repo=repo)
    params = {"state": "open", "per_page": 20, "page": 1}
    headers = { "Accept": "application/vnd.github+json", "User-Agent": "github-issues-cli" }

    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
    except requests.RequestException:
        print("Error: Repository not found or inaccessible.")
        return

    if response.status_code != 200:
        print("Error: Repository not found or inaccessible.")
        return

    if response.status_code == 404:
        print("Error: Repository not found or inaccessible.")
        return

    try:
        data = response.json()
    except ValueError:
        print("Error: Repository not found or inaccessible.")
        return

    if not isinstance(data, list):
        print("Error: Repository not found or inaccessible.")
        return

    issues_only = [item for item in data if "pull_request" not in item]

    if not issues_only:
        print("No open issues found.")
        return

    for issue in issues_only:
        number = issue["number"]
        title = issue["title"]
        created_at = _format_date(issue["created_at"])
        print(f"[{number}] {title} (created at {created_at})")

if __name__ == "__main__":
    # Parse command-line arguments for repository owner and name
    parser = argparse.ArgumentParser(
        description="Fetch open GitHub issues for a specified repository."
    )
    parser.add_argument("--owner", required=True, help="GitHub repo owner or organization")
    parser.add_argument("--repo", required=True, help="GitHub repository name")
    args = parser.parse_args()

    # Invoke the fetch_issues function with provided arguments
    fetch_issues(args.owner, args.repo)
