# automation-file-organizer

> Automation — Intelligent File Organizer & Reporter

`Automation` `File Processing` `CSV` `Pandas`

---

## Overview

Create a professional file organization and analysis automation tool.

Requirements:
- First, GENERATE a test directory structure with 100+ fake files:
  Create ./test_files/ with subdirectories and files of various types:
  * 30 .csv files with realistic names and sizes (write actual small CSVs)
  * 20 .json files (write actual JSON data)
  * 15 .txt files (write actual text content)
  * 10 .xlsx files (placeholder, just create them)
  * 10 .log files (write log-like content)
  * 8 .py files (write minimal Python content)
  * 7 other types (.pdf placeholder, .xml, etc.)
  Include duplicate co

## Features

- First, GENERATE a test directory structure with 100+ fake files:
- 30 .csv files with realistic names and sizes (write actual small CSVs)
- 20 .json files (write actual JSON data)
- 15 .txt files (write actual text content)
- 10 .xlsx files (placeholder, just create them)
- 10 .log files (write log-like content)
- 8 .py files (write minimal Python content)
- 7 other types (.pdf placeholder, .xml, etc.)
- FileOrganizer class:
- scan_directory(path) → walk all files, collect metadata
- get_file_metadata(path) → size, extension, created, modified, md5_hash
- detect_duplicates(files) → group by md5 hash
- categorize_by_type(files) → map extension → category
- categorize_by_date(files) → by year/month of modification
- analyze_sizes(files) → distribution, largest files, empty files
- organize_plan(files, strategy) → generate move plan without executing
- generate_report(files, duplicates) → comprehensive inventory
- Save: file_inventory.csv, duplicates_report.csv, organization_plan.csv,
- Print: total files, total size (formatted), duplicate waste, files by type table

---

## Tech Stack

| Library | Purpose |
|---|---|
| `openpyxl` | Data processing |
| `pandas` | Data processing |

---

## Quick Start

```bash
git clone https://github.com/makino-p/automation-file-organizer.git
cd automation-file-organizer
pip install openpyxl pandas
python solution.py
```

## Dependencies

```bash
pip install openpyxl pandas
```

## Key Functions

- `generate_test_files()`
- `generate_csv_files()`
- `generate_json_files()`
- `generate_txt_files()`
- `generate_xlsx_files()`
- `generate_log_files()`
- `generate_py_files()`
- `generate_other_files()`
- `format_size()`
- `calculate_duplicate_waste()`
- `main()`
- `scan_directory()`
- `get_file_metadata()`
- `calculate_md5()`
- `detect_duplicates()`

## Output Files

| File | Description |
|---|---|
| `.git` | Generated output |
| `duplicates_report.csv` | Generated output |
| `file_inventory.csv` | Generated output |
| `organization_plan.csv` | Generated output |
| `size_analysis.csv` | Generated output |
| `test_files` | Generated output |

---

## Project Stats

- **Lines of code**: 377
- **Functions**: 22
- **Output files**: 6

---

## Skills Demonstrated

`Automation` `File Processing` `CSV` `Pandas`

---

## License

MIT
