# Validation Report

## Execution checks

| Check | Result |
|---|---|
| Deterministic pipeline | Passed |
| Sample records processed | 12 |
| High or Critical findings | 5 |
| Dataset generator execution | Passed, produced 6 records |
| Python source compilation | Passed |
| Dry module import | Passed, 10 modules imported |
| Automated tests | Passed: 4 tests, with 4 deprecation warnings from the installed ADK version |
| Presentation opens | Passed, 19 slides |
| Presentation editorial review | Passed: standard terms, presenter placeholder, governance sentence and future-state labels applied |
| Secret scan | Passed |
| Absolute local path scan | Passed |

## Dependency check

The code imports `pandas` and `google.adk`. `pytest` is required for the supplied tests. These dependencies are included in the root `requirements.txt`. No API key is required for the deterministic pipeline or tests.

## Presentation consistency

The presentation and documentation use **Treasury Compliance Intelligence Platform** as the full platform name and **GFCA Treasury Orchestrator Agent** on first reference. Projected percentages and unimplemented enterprise capabilities are visibly labelled as projected, planned or future state. The deck distinguishes these claims from the measured results of the current 12-record prototype.

## Submission format

No `submission.csv` was present or required by the project documents. This is an open-ended, manually judged capstone submission centred on a project write-up, code, presentation and demonstration. The retained submission artefact is `submission/KAGGLE_WRITEUP.md`.

## Hygiene findings

- Secret findings: None
- Absolute local path findings: None
- Virtual environments, caches, Git history and temporary files: excluded
