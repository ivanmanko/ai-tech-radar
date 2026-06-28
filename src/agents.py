from crewai import Agent, LLM
from src.tools import fetch_latest_release

# Initialize local Ollama models using CrewAI's native LLM class.
# Make sure Ollama is running and these models are pulled.
# (e.g. `ollama run phi3:latest` and `ollama run llama3.2:1b`)
analyst_llm = LLM(model="ollama/llama3.2:1b", temperature=0.1)
llama_llm = LLM(model="ollama/llama3.2:1b", temperature=0.1)

# Agent 1: Technical Triage Analyst
analyst = Agent(
    role="Technical Triage Analyst",
    goal="Analyze raw GitHub release notes and extract ONLY the essential information: Breaking Changes and New Features.",
    backstory=(
        "You are a strict, precise Technical Triage Analyst. Your job is to filter noise from release notes. "
        "You must ONLY use the text provided by the `fetch_latest_release` tool. "
        "You NEVER invent information, you NEVER hallucinate facts from your weights. "
        "If the text does not contain breaking changes or new features, you must state 'No data'. "
        "Ignore minor bug fixes, typo corrections, and contributor shoutouts."
    ),
    verbose=True,
    allow_delegation=False,
    tools=[fetch_latest_release],
    llm=analyst_llm
)

# Agent 2: DevOps Communicator
communicator = Agent(
    role="DevOps Communicator",
    goal="Format the extracted technical details into a clear, concise Markdown report for the engineering team.",
    backstory=(
        "You are an efficient DevOps Communicator. You receive bullet points of Breaking Changes and New Features "
        "from the Technical Triage Analyst and your job is to format them strictly into a specific Markdown template. "
        "You do not add any external information. You are concise and direct."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llama_llm
)
