import os
import requests

from dotenv import load_dotenv

load_dotenv()


class GitHubClient:

    def __init__(self):

        self.token = os.getenv("GITHUB_TOKEN")
        self.owner = os.getenv("GITHUB_REPO_OWNER")
        self.repo = os.getenv("GITHUB_REPO_NAME")

        if not self.token:
            raise ValueError("GITHUB_TOKEN is missing from .env")

        if not self.owner or not self.repo:
            raise ValueError("GitHub repository details are missing from .env")

        self.base_url = "https://api.github.com"

        self.headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {self.token}",
            "X-GitHub-Api-Version": "2022-11-28"
        }

    def get_workflow_runs(self):

        url = (
            f"{self.base_url}/repos/{self.owner}/{self.repo}"
            "/actions/runs"
        )

        response = requests.get(
            url,
            headers=self.headers,
            params={"per_page": 10},
            timeout=30
        )

        if response.status_code == 401:
            raise Exception("Authentication failed. Check your GitHub token.")

        if response.status_code == 403:
            raise Exception("Access forbidden. Check your token permissions.")

        if response.status_code == 404:
            raise Exception("Repository not found or you lack access.")

        response.raise_for_status()

        return response.json()