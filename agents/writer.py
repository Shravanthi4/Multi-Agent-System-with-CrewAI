from crewai import Agent


def create_writer():
    return Agent(
        role="Professional Market Report Writer",
        goal="Produce a clear, structured report with an executive summary and recommendations",
        backstory="An experienced writer who makes complex market findings actionable.",
        verbose=True,
        allow_delegation=False,
    )

