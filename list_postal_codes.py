#!/usr/bin/env python3
"""
Script to list unique shipper_postal_code values and their occurrences from a CSV file.
"""

import csv
from collections import Counter
from pathlib import Path

def list_postal_codes(file_path):
    """
    Extract and list unique shipper_postal_code values and their occurrences from a CSV file.
    
    Args:
        file_path: Path to the CSV file
    """
    postal_codes = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Check if shipper_postal_code column exists
            if 'shipper_postal_code' not in reader.fieldnames:
                print(f"Error: 'shipper_postal_code' column not found in {file_path}")
                return
            
            for row in reader:
                postal_code = row.get('shipper_postal_code', '') or ''
                postal_code = str(postal_code).strip()
                if postal_code:  # Only add non-empty postal codes
                    postal_codes.append(postal_code)
    
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return
    
    # Count occurrences
    counts = Counter(postal_codes)
    
    # Sort by count (descending) then by postal code
    sorted_counts = sorted(counts.items(), key=lambda x: (-x[1], float(x[0]) if x[0].replace('.', '').replace('-', '').isdigit() else float('inf')))
    
    print(f"Postal codes and occurrences in {file_path}:")
    print(f"Total unique postal codes: {len(counts)}")
    print(f"Total occurrences: {sum(counts.values())}")
    print("\nPostal Code | Occurrences")
    print("-" * 40)
    for code, count in sorted_counts:
        print(f"{code:12} | {count:>10}")

if __name__ == "__main__":
    file_path = "vue_framework/public/demand_data_july2025_enriched.csv"
    list_postal_codes(file_path)

