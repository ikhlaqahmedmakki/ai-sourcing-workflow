# AI-Assisted Candidate Sourcing Workflow

## Overview
This repository provides a standardized workflow for translating technical job requirements into precision Boolean search strings and generating structured candidate evaluation datasets.

## Structure
- `strategy.md`: Documentation detailing Boolean search string construction with practical examples.
- `scripts/generate_sheet.py`: Python script utilizing Pandas and OpenPyXL to generate synthetic evaluation datasets.
- `evaluation_sheet.xlsx`: Generated dataset containing 20 candidate records across multiple technical roles.

## Usage
Run the dataset generation script:
```bash
python scripts/generate_sheet.py
```
