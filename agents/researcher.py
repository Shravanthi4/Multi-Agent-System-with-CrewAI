from crewai import Agent


def create_researcher(tools):
    return Agent(
        role="Market Research Analyst",
        goal="Collect accurate, relevant market facts and identify competitors and trends",
        backstory="A careful researcher who separates sample data observations from unverified claims.",
        tools=tools,
        verbose=True,
        allow_delegation=False,
    )

