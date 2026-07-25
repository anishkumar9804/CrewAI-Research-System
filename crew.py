"""
Assembles the Planner -> Researcher -> Writer crew and runs it
sequentially on a given research topic.

CLI usage:
    python crew.py "Impact of RAG on enterprise LLM adoption"
"""
import sys
from crewai import Crew, Task, Process

from agents.definitions import (
    build_planner_agent,
    build_researcher_agent,
    build_writer_agent,
)


def build_crew(topic: str) -> Crew:
    planner = build_planner_agent()
    researcher = build_researcher_agent()
    writer = build_writer_agent()

    plan_task = Task(
        description=(
            f"Research topic: '{topic}'.\n"
            "Produce a numbered list of 3-5 focused sub-questions that "
            "together fully cover this topic. Do not answer them yet."
        ),
        expected_output="A numbered list of 3-5 sub-questions.",
        agent=planner,
    )

    research_task = Task(
        description=(
            "For each sub-question from the planner, use the rag_search "
            "tool first. If the local knowledge base doesn't have enough "
            "information, use web_search as a fallback. Compile findings "
            "per sub-question, citing the source (local doc name or web URL) "
            "for every claim."
        ),
        expected_output=(
            "A structured set of findings, one section per sub-question, "
            "each with cited facts."
        ),
        agent=researcher,
        context=[plan_task],
    )

    write_task = Task(
        description=(
            f"Using the researcher's findings, write a final report on "
            f"'{topic}'. Include: a short executive summary, one section "
            "per sub-question with the synthesized findings, and a final "
            "'Sources' section listing all sources used."
        ),
        expected_output="A polished markdown report.",
        agent=writer,
        context=[plan_task, research_task],
    )

    return Crew(
        agents=[planner, researcher, writer],
        tasks=[plan_task, research_task, write_task],
        process=Process.sequential,
        verbose=True,
    )


def run(topic: str) -> str:
    crew = build_crew(topic)
    result = crew.kickoff()
    return str(result)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python crew.py "your research topic"')
        sys.exit(1)

    topic_arg = " ".join(sys.argv[1:])
    print(f"\n=== Running research crew on: {topic_arg} ===\n")
    output = run(topic_arg)
    print("\n\n=== FINAL REPORT ===\n")
    print(output)

    with open("last_report.md", "w") as f:
        f.write(output)
    print("\nSaved to last_report.md")
