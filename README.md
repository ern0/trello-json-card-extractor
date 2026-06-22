# Trello JSON Card Extractor

Extract cards from a Trello board export and generate reports.

## Features

* Extract cards from a specified list.
* Preserve card order.
* Optional reverse order.
* Export to HTML.
* Export to Excel (`.xlsx`).
* Extract card descriptions.
* Extract checklists with completed (`☑`) and incomplete (`☐`) items.
* Full UTF-8 support (including accented and non-English characters).

## Requirements

* Python 3
* `openpyxl` (required for Excel export)

Install the dependency:

```bash
python3 -m pip install openpyxl
```

If your Python installation is managed externally (for example by Homebrew on macOS), create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install openpyxl
```

## Usage

### HTML export

```bash
python3 trello_extract.py \
    --file board.json \
    --list "Done" \
    --output html \
    --outfile report.html
```

### Excel export

```bash
python3 trello_extract.py \
    --file board.json \
    --list "Done" \
    --output xlsx \
    --outfile report.xlsx
```

### Reverse card order

```bash
python3 trello_extract.py \
    --file board.json \
    --list "Done" \
    --reverse
```

## Command-line arguments

| Argument    | Description                     |
| ----------- | ------------------------------- |
| `--file`    | Trello JSON export file         |
| `--list`    | Name of the list to extract     |
| `--output`  | Output format: `html` or `xlsx` |
| `--outfile` | Output filename                 |
| `--reverse` | Reverse card order              |

## HTML output

The generated HTML file uses UTF-8 encoding and includes:

* Card title
* Card description
* Checklists
* Checklist item status (`☑` / `☐`)

## Excel output

The generated workbook contains:

* Card title
* Description
* Checklist name
* Checklist item
* Completion status

## Example

```
Card: Release v1.0
Description: Final release

Checklist: QA
☑ Run tests
☑ Review docs
☐ Publish release
```
