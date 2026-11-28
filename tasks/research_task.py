from crewai import Task


def create_research_task(agent, topic):
    return Task(
        description=(
            f"Research this topic using the project dataset: {topic}. "
            "Identify competitors, trends, customer groups, product characteristics, "
            "and clearly label insights derived from synthetic sample data."
        ),
        expected_output="A bullet list of research findings, competitors, trends, and source limitations.",
        agent=agent,
    )

