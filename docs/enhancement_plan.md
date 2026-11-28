# CrewAI Enhancement Plan

## Goal
Extend the project beyond a mock/local workflow so the researcher can use live sources while preserving explicit mock-versus-live labeling.

## Technique
- Add CrewAI `SerperDevTool` or approved web-search tooling.
- Add a local file-reading tool for uploaded CSV/PDF/TXT files.
- Add a Markdown report-writing tool.
- Integrate tools by role rather than granting every agent every capability.

## Expected Improvements (Hypothesis)
Research coverage and evidence currency may improve. Accuracy cannot be claimed until live, representative source tests are completed.

## Files to Change
- `tools/research_tools.py`
- `agents/researcher.py`
- `crew.py`
- `app.py`
- `requirements.txt`

## New Libraries and Data Sources
- `crewai-tools`
- Optional Serper API
- Public or licensed market datasets
- Primary survey data

## Implementation Subtasks
1. Add web-search and source-citation handling (under two hours).
2. Add validated file-read/write tools (under two hours).
3. Add live/mock status reporting and integration tests (under two hours).

## Approval
Mentor approval: **Pending**
