#!/usr/bin/env python3
"""
Script to count the names and occurrences of shipper_postal_code
from CSV files in the data directory.
"""

import csv
from collections import Counter
from pathlib import Path

def count_shipper_postal_codes(file_path):
    """
    Count occurrences of shipper_postal_code from a CSV file.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        Counter object with postal codes as keys and counts as values
    """
    postal_codes = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Check if shipper_postal_code column exists
            if 'shipper_postal_code' not in reader.fieldnames:
                print(f"Warning: 'shipper_postal_code' column not found in {file_path}")
                return Counter()
            
            for row in reader:
                postal_code = row.get('shipper_postal_code', '') or ''
                # Handle None values and convert to string, then strip
                postal_code = str(postal_code).strip()
                if postal_code:  # Only count non-empty postal codes
                    postal_codes.append(postal_code)
    
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return Counter()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return Counter()
    
    return Counter(postal_codes)

def main():
    """Main function to count shipper_postal_codes from data files."""
    
    # Files that contain shipper_postal_code
    data_files = [
        'data/demand_data_july2025_enriched.csv',
        'data/demand_data_july2025.csv',
        'data/demand_data_geocoded.csv'
    ]
    
    # Combine counts from all files
    all_counts = Counter()
    
    for file_path in data_files:
        file = Path(file_path)
        if file.exists():
            print(f"\nProcessing: {file_path}")
            counts = count_shipper_postal_codes(file_path)
            all_counts.update(counts)
            print(f"  Found {len(counts)} unique postal codes")
        else:
            print(f"\nSkipping (not found): {file_path}")
    
    # Display results
    print("\n" + "="*60)
    print("SHIPPER POSTAL CODE COUNTS")
    print("="*60)
    
    if not all_counts:
        print("No postal codes found in any file.")
        return
    
    # Sort by count (descending) then by postal code
    sorted_counts = sorted(all_counts.items(), key=lambda x: (-x[1], x[0]))
    
    print(f"\nTotal unique postal codes: {len(all_counts)}")
    print(f"Total occurrences: {sum(all_counts.values())}")
    print("\nPostal Code | Count")
    print("-" * 60)
    
    for postal_code, count in sorted_counts:
        print(f"{postal_code:12} | {count:>6}")
    
    # Summary statistics
    print("\n" + "="*60)
    print("SUMMARY STATISTICS")
    print("="*60)
    print(f"Most common postal code: {sorted_counts[0][0]} ({sorted_counts[0][1]} occurrences)")
    print(f"Least common postal code: {sorted_counts[-1][0]} ({sorted_counts[-1][1]} occurrence(s))")
    
    if len(sorted_counts) > 1:
        counts_only = [count for _, count in sorted_counts]
        print(f"Average occurrences per postal code: {sum(counts_only) / len(counts_only):.2f}")

if __name__ == "__main__":
    main()

