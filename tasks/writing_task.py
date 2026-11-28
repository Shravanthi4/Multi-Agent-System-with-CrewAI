from crewai import Task


def create_writing_task(agent, research_task, analysis_task, topic):
    return Task(
        description=(
            f"Write a professional market research report for: {topic}. "
            "Include executive summary, methodology, findings, competitor comparison, "
            "opportunities, threats, recommendations, limitations, and next steps."
        ),
        expected_output="A complete Markdown market research report.",
        agent=agent,
        context=[research_task, analysis_task],
    )

