import requests
from crewai.tools import tool

@tool("fetch_latest_release")
def fetch_latest_release(repo_name: str) -> str:
    """Fetches the latest release notes from a public GitHub repository.
    Example repo_name: 'tiangolo/fastapi' or 'langchain-ai/langchain'
    """
    url = f"https://api.github.com/repos/{repo_name}/releases/latest"
    # To prevent rate limiting errors while parsing, it's highly recommended
    # to pass a github token if available. But for this zero-cost demonstration
    # we'll stick to the unauthenticated API.
    headers = {
        "Accept": "application/vnd.github.v3+json"
    }
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            return f"Version: {data.get('tag_name', 'Unknown')}\n\nNotes:\n{data.get('body', 'No release notes provided.')}"
        elif response.status_code == 403:
            return "Error: GitHub API rate limit exceeded."
        elif response.status_code == 404:
            return f"Error: Repository '{repo_name}' not found or has no releases."
        else:
            return f"Error fetching release notes. Status code: {response.status_code}"
    except Exception as e:
        return f"Error fetching release notes: {str(e)}"
