from crewai import Task


def create_analysis_task(agent, research_task, topic):
    return Task(
        description=(
            f"Analyse the research findings for: {topic}. "
            "Compare competitors and identify opportunities, threats, patterns, and priorities."
        ),
        expected_output="A concise strategic analysis with opportunities, threats, and recommendations.",
        agent=agent,
        context=[research_task],
    )

