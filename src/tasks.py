from crewai import Task
from src.agents import analyst, communicator

def create_extraction_task(repo_name: str) -> Task:
    """Creates the task for the Analyst to extract information."""
    return Task(
        description=(
            f"Use the `fetch_latest_release` tool to get the release notes for the repository '{repo_name}'. "
            "Read the raw text and extract two lists: \n"
            "1) Breaking Changes\n"
            "2) New Features\n"
            "If either list is empty based on the text, explicitly write 'None found'. "
            "Do NOT include bug fixes, documentation updates, or contributor thanks. "
            "Return the lists clearly separated."
        ),
        expected_output="A list of Breaking Changes and a list of New Features extracted from the release notes.",
        agent=analyst
    )

def create_formatting_task(repo_name: str) -> Task:
    """Creates the task for the Communicator to format the output."""
    return Task(
        description=(
            "Take the extracted lists of Breaking Changes and New Features from the Analyst and format them "
            "into the following Markdown template:\n\n"
            f"📦 **Repository:** {repo_name} | **Version:** [Extract Version from Analyst's output or write Unknown]\n"
            "🚨 **Breaking Changes:**\n"
            "- [List breaking changes here, or 'None found']\n\n"
            "✨ **New Features:**\n"
            "- [List new features here, or 'None found']\n\n"
            "Do NOT add any introductory or concluding text. Just output the formatted markdown."
        ),
        expected_output="A Markdown block containing the formatted repository release information.",
        agent=communicator
    )
