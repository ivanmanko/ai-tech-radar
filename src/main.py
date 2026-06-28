import os
from crewai import Crew, Process
from src.tasks import create_extraction_task, create_formatting_task

def main():
    # Target repositories to track
    repositories = [
        "tiangolo/fastapi",
        "langchain-ai/langchain",
        "ollama/ollama"
    ]
    
    print("Starting AI Tech Radar Analysis...\n")
    
    final_report_sections = []
    
    for repo in repositories:
        print(f"--- Analyzing {repo} ---")
        
        extraction_task = create_extraction_task(repo)
        formatting_task = create_formatting_task(repo)
        
        # We create a Crew for each repository to process them independently.
        crew = Crew(
            agents=[extraction_task.agent, formatting_task.agent],
            tasks=[extraction_task, formatting_task],
            process=Process.sequential,
            verbose=True
        )
        
        try:
            result = crew.kickoff()
            # crew.kickoff() returns a CrewOutput object in recent CrewAI versions.
            # We can get the raw string via str(result) or result.raw
            final_report_sections.append(str(result))
        except Exception as e:
            error_msg = f"Error processing {repo}: {str(e)}"
            print(error_msg)
            final_report_sections.append(f"📦 **Repository:** {repo}\n🚨 **Error:** {str(e)}\n")
            
        print(f"--- Finished {repo} ---\n")

    # Combine sections into final Markdown report
    report_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "output", "report.md")
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("# 📡 AI Tech Radar - Daily Release Report\n\n")
        f.write("\n\n---\n\n".join(final_report_sections))
        
    print(f"\n✅ Report generated successfully at: {report_path}")

if __name__ == "__main__":
    main()
