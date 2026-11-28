import os
from pathlib import Path
from dotenv import load_dotenv
import pandas as pd

load_dotenv()


def mock_report(topic: str) -> str:
    csv_path = Path(__file__).parent / "data" / "sample_dataset.csv"
    df = pd.read_csv(csv_path)
    counts = df["market_demand"].value_counts()
    top = counts.index[0]
    return f"""# Market Research Report

## Executive Summary
This is a **mock report** generated without live API access for the topic:
**{topic}**

The synthetic dataset contains {len(df)} records and shows that the most common
market-demand category is **{top}**.

## Methodology
- Local synthetic market research dataset
- No web search performed
- No claim is made that this represents real market statistics

## Findings
{chr(10).join(f"- {category}: {count} records" for category, count in counts.items())}

## Opportunities
- Validate demand categories with real customer and market surveys.
- Expand data collection for regions and competitor segments.

## Threats
- Synthetic results cannot support investment decisions.
- Missing real-world competitor and price evidence.

## Recommendations
1. Collect live primary and secondary data.
2. Retrain the classification model on representative data.
3. Pilot low-risk market experiments before scaling.

## Limitations
Live research API credentials were not used. This report is not financial or market advice.
"""


def run_crew(topic: str) -> str:
    mock_mode = os.getenv("CREWAI_MOCK_MODE", "true").lower() == "true"
    if mock_mode or not os.getenv("OPENAI_API_KEY"):
        report = mock_report(topic)
    else:
        try:
            from crewai import Crew, Process
            from agents.researcher import create_researcher
            from agents.analyst import create_analyst
            from agents.writer import create_writer
            from tasks.research_task import create_research_task
            from tasks.analysis_task import create_analysis_task
            from tasks.writing_task import create_writing_task
            from tools.research_tools import get_research_tools

            tools = get_research_tools()
            researcher = create_researcher(tools)
            analyst = create_analyst()
            writer = create_writer()
            research_task = create_research_task(researcher, topic)
            analysis_task = create_analysis_task(analyst, research_task, topic)
            writing_task = create_writing_task(writer, research_task, analysis_task, topic)
            crew = Crew(
                agents=[researcher, analyst, writer],
                tasks=[research_task, analysis_task, writing_task],
                process=Process.sequential,
                verbose=True,
            )
            result = crew.kickoff()
            report = str(result)
        except Exception as exc:
            return f"# CrewAI Execution Error\n\n{type(exc).__name__}: {exc}\n"

    output = Path(__file__).parent / "results" / "market_research_report.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    return report
