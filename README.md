# Trello JSON Card Extractor

**99% vibecoded**

A Python script to extract card names and descriptions from a Trello JSON export, organized by list name, with HTML output.

## Features

- Extract cards from a specific Trello list by name
- Preserve card order as they appear in Trello
- Option to reverse card order with `--reverse` flag
- Output in HTML format with card descriptions as italic text
- Handles both `cards` array and `updateCard` actions for comprehensive card extraction

## Installation

### Prerequisites
- Python 3.6 or higher
- No additional pip packages required (uses only standard library)

### Download

Save the script as `trello_extract.py`.

Make it executable (Linux/Mac):
```bash
chmod +x trello_extract.py
```

## Usage

### Basic Syntax
```bash
trello_extract.py --list "LIST_NAME" --file "trello_export.json"
```

### Command Line Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--list` | Yes | The name of the Trello list to extract cards from |
| `--file` | Yes | Path to the Trello JSON export file |
| `--reverse` | No | Reverse the order of cards in the output |

### Examples

#### 1. Basic Card Extraction
Extract all cards from a list named "To Do":
```bash
trello_extract.py --list "To Do" --file board_export.json
```

**Output:**
```html
<html><body><ul>
 <li> Task 1
 <br/> <i> Description of task 1 </i>
</li>
 <li> Task 2
 <br/> <i> Description of task 2 </i>
</li>
 <li> Task 3
</li>
</ul></body></html>
```

#### 2. Reverse Card Order
Display cards in reverse order (bottom to top):
```bash
trello_extract.py --list "In Progress" --file board_export.json --reverse
```

#### 3. List with Spaces in Name
Use quotes for list names with spaces:
```bash
trello_extract.py --list "Sprint 2024 - Q1" --file export.json
```

#### 4. Save Output to File
Redirect output to an HTML file:
```bash
trello_extract.py --list "Done" --file board.json > cards.html
```

#### 5. Pipe to Web Server
Serve the output directly:
```bash
trello_extract.py --list "Backlog" --file board.json | nc -l 8080
```

## How It Works

### 1. Finding the List
The script scans the `actions` array in your Trello JSON to find the list ID that matches the provided list name. It looks for `updateCard` actions that contain list information.

### 2. Extracting Cards
The script uses two methods to find cards:

- **Primary Method**: Scans `updateCard` actions to find cards that are currently in the target list, preserving the order they appear in the actions
- **Fallback Method**: If no cards are found via actions, it checks the `cards` array directly, filtering by `idList`

### 3. Card Information
For each card, the script extracts:
- Card name (title)
- Card description (if available)

### 4. HTML Output
Generates a simple HTML list:
```html
<li> Card Name
 <br/> <i> Card Description </i>
</li>
```

## Example Trello JSON Structure

The script expects a Trello JSON export with this structure:

```json
{
  "cards": [
    {
      "id": "card123",
      "name": "Task 1",
      "desc": "Description here",
      "idList": "list456"
    }
  ],
  "actions": [
    {
      "type": "updateCard",
      "data": {
        "card": {
          "id": "card123",
          "name": "Task 1",
          "desc": "Description here"
        },
        "listAfter": {
          "id": "list456",
          "name": "To Do"
        },
        "listBefore": {
          "id": "list789",
          "name": "Backlog"
        }
      }
    }
  ]
}
```

## Use Cases

### Project Management Dashboard
Generate a quick HTML view of a specific column:
```bash
trello_extract.py --list "In Progress" --file project.json > dashboard.html
```

### Daily Standup Report
Show what's in the "Done" column, reversed (newest first):
```bash
trello_extract.py --list "Done" --file board.json --reverse > standup.html
```

### Documentation Generation
Extract cards from a "Documentation" list to create an index:
```bash
trello_extract.py --list "Documentation" --file board.json > docs.html
```

### Task Audit
List all cards in a specific column for review:
```bash
trello_extract.py --list "Review" --file board.json > review.html
```

## Error Handling

The script provides clear error messages for common issues:

| Error | Cause | Solution |
|-------|-------|----------|
| `File 'filename' not found` | The specified JSON file doesn't exist | Check the file path and name |
| `Invalid JSON in file` | The JSON file is malformed | Validate the JSON file format |
| `'actions' key not found` | The JSON doesn't have an actions array | Ensure it's a valid Trello export |
| `List not found` | The specified list name doesn't exist | Check the list name spelling and case |
| `No cards found in this list` | The list exists but has no cards | Verify the list has cards |

## Tips

1. **Export fresh data**: Always use a recent Trello export for accurate results
2. **Case sensitivity**: List names are case-sensitive, match exactly
3. **Special characters**: Use quotes around list names with spaces or special characters
4. **HTML output**: The output is valid HTML5, ready to embed in web pages
5. **Combine with other tools**: Pipe the output to `grep`, `sed`, or other text processors for additional filtering

## Limitations

- Only works with Trello JSON exports (not direct API calls)
- List names must exactly match (case-sensitive)
- Cards without descriptions will show only the name
- Doesn't handle card labels, checklists, or attachments

## Contributing

Feel free to submit issues or pull requests for:
- Additional output formats (Markdown, CSV, JSON)
- Card filtering options (by label, due date, etc.)
- Support for nested checklist items
- Integration with Trello API

## License

This script is provided as-is under the MIT License.
