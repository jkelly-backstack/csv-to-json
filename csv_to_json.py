#!/usr/bin/env python3
"""
CSV to JSON Converter - Convert CSV files to JSON with flexible options.
"""

import csv
import json
import argparse
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime


def csv_to_json(input_file: str, output_file: str = None, 
                delimiter: str = ',', encoding: str = 'utf-8',
                flatten: bool = False, pretty: bool = True) -> List[Dict[str, Any]]:
    """Convert CSV to JSON."""
    results = []
    
    with open(input_file, 'r', encoding=encoding) as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        for row in reader:
            if flatten:
                row = {k: v for k, v in row.items() if v}
            results.append(row)
    
    output = results
    if pretty:
        output = json.dumps(results, indent=2, ensure_ascii=False)
    elif output_file:
        output = json.dumps(results, ensure_ascii=False)
    
    if output_file:
        with open(output_file, 'w', encoding=encoding) as f:
            f.write(output if pretty else json.dumps(results, indent=2, ensure_ascii=False))
        print(f"Converted {len(results)} rows to {output_file}")
    
    return results


def csv_array_to_json(csv_content: str, delimiter: str = ',') -> str:
    """Convert CSV string to JSON array string."""
    lines = [line.strip() for line in csv_content.strip().split('\n') if line.strip()]
    if not lines:
        return '[]'
    
    reader = csv.DictReader(lines, delimiter=delimiter)
    return json.dumps(list(reader), indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="Convert CSV files to JSON format"
    )
    parser.add_argument('input', help='Input CSV file (or - for stdin)')
    parser.add_argument('-o', '--output', help='Output JSON file')
    parser.add_argument('-d', '--delimiter', default=',', help='CSV delimiter')
    parser.add_argument('-e', '--encoding', default='utf-8', help='File encoding')
    parser.add_argument('-f', '--flatten', action='store_true', help='Remove empty values')
    parser.add_argument('-c', '--compact', action='store_true', help='Compact output (no indentation)')
    
    args = parser.parse_args()
    
    if args.input == '-':
        csv_content = ''
        for line in __import__('sys').stdin:
            csv_content += line
        result = csv_array_to_json(csv_content, args.delimiter)
        print(result if args.compact else result)
        return
    
    results = csv_to_json(
        args.input,
        args.output,
        args.delimiter,
        args.encoding,
        args.flatten,
        not args.compact
    )
    
    if not args.output:
        print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
