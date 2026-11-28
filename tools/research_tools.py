import csv
from pathlib import Path
from crewai.tools import BaseTool


class DatasetReaderTool(BaseTool):
    name: str = "dataset_reader"
    description: str = "Read the local synthetic market research CSV and summarize available columns."

    def _run(self) -> str:
        path = Path(__file__).resolve().parents[1] / "data" / "sample_dataset.csv"
        with path.open("r", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        if not rows:
            return "No records found."
        return f"Loaded {len(rows)} synthetic records. Columns: {', '.join(rows[0].keys())}"


class ReportWriterTool(BaseTool):
    name: str = "report_writer"
    description: str = "Write the generated report to the results directory."

    def _run(self, content: str) -> str:
        output = Path(__file__).resolve().parents[1] / "results" / "market_research_report.md"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(content, encoding="utf-8")
        return str(output)


def get_research_tools():
    return [DatasetReaderTool(), ReportWriterTool()]

