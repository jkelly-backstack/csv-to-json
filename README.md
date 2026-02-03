# CSV to JSON Converter

Convert CSV files to JSON format with flexible options.

## Features

- Converts CSV to JSON array
- Supports custom delimiters (comma, tab, semicolon)
- Handles encoding (UTF-8, etc.)
- Removes empty values with --flatten
- Pipe-friendly (stdin support)
- Zero dependencies (stdlib only)

## Usage

### Basic conversion
```bash
python csv_to_json.py data.csv -o data.json
```

### Custom delimiter
```bash
python csv_to_json.py data.csv -d '\t' -o data.json
```

### From stdin
```bash
cat data.csv | python csv_to_json.py - -o data.json
```

### Compact output
```bash
python csv_to_json.py data.csv -c -o data.json
```

## Example

**input.csv:**
```csv
name,email,age
Alice,alice@example.com,30
Bob,bob@example.com,25
```

**output.json:**
```json
[
  {"name": "Alice", "email": "alice@example.com", "age": "30"},
  {"name": "Bob", "email": "bob@example.com", "age": "25"}
]
```

## Support

If this tool helps you, consider supporting development:
- GitHub Sponsors: @aidencole
- Ko-fi: ko-fi.com/aidencole
