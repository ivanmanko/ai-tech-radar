# AI Tech Radar 📡

A multi-agent daily release analyzer designed to fetch updates for key backend and AI infrastructure components, extracting only the most critical information (Breaking Changes and New Features) and summarizing it into a clean Markdown report.

## 🧠 Engineering Decisions

This project is built to demonstrate a senior engineering approach to generative AI applications, focusing on architectural efficiency, cost, and reliability rather than simply throwing a massive LLM at every problem.

### 1. Zero Hallucinations Control
We strictly control the context window. The models do not generate facts from their weights. Instead, they act purely as Extractors and Formatters. 
- The `fetch_latest_release` tool provides raw, ironclad JSON/Markdown data from the public GitHub API.
- The prompt explicitly forces the models to use **ONLY** the provided text and write "None found" if no data is present.
- The `temperature` is strictly set to `0.1` to maximize deterministic behavior.

### 2. Cost Efficiency via Local Models (1B-8B)
Summarizing release logs is a straightforward NLP task that does not require the reasoning IQ of massive models like GPT-4o or Claude 3.5 Sonnet. 
- **Analytics:** Powered by `phi3:latest` (Microsoft's highly capable 3.8B model, known for excellent instruction following).
- **Formatting:** Powered by `llama3.2:1b` (Meta's ultra-fast 1B model, perfect for templating and text transformation).
Running these locally via Ollama means **zero API costs**, allowing this script to run silently on a cron job 365 days a year.

### 3. Separation of Concerns (Multi-Agent Architecture)
We use the **CrewAI** orchestration framework to isolate responsibilities, preventing "language salad" and ensuring specialized behavior:
- **The Filter (Technical Triage Analyst):** Responsible for executing tools, fetching data, reading the dense changelogs, and extracting raw lists of Breaking Changes and Features.
- **The Formatter (DevOps Communicator):** Responsible for taking the Analyst's raw output and formatting it into a beautiful, consistent Markdown structure for the team to read.

---

## 🚀 How to Run

### Prerequisites
1. Install [Ollama](https://ollama.com/).
2. Pull the required models:
   ```bash
   ollama run phi3:latest
   ollama run llama3.2:1b
   ```
3. Have Python 3.10+ installed.

### Setup
1. Clone this repository.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

### Execution
Run the main script:
```bash
python -m src.main
```
The final generated report will be saved to `output/report.md`.
