from crewai import Agent


def create_analyst(tools=None):
    return Agent(
        role="Market Strategy Analyst",
        goal="Turn research findings into opportunities, threats, comparisons, and insights",
        backstory="A business analyst who prefers evidence-based recommendations.",
        tools=tools or [],
        verbose=True,
        allow_delegation=False,
    )

