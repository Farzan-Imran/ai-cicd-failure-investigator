from github_investigator.github_client import GitHubClient


def main():

    print("\nAI CI/CD Failure Investigator")
    print("=" * 40)

    github = GitHubClient()

    print("\nConnecting to GitHub...")

    data = github.get_workflow_runs()

    workflow_runs = data.get("workflow_runs", [])

    print(f"\nFound {len(workflow_runs)} workflow runs.\n")

    for run in workflow_runs:

        print("-" * 40)

        print(f"Workflow: {run['name']}")
        print(f"Status: {run['status']}")
        print(f"Conclusion: {run['conclusion']}")
        print(f"Run Number: {run['run_number']}")
        print(f"URL: {run['html_url']}")


if __name__ == "__main__":
    main()