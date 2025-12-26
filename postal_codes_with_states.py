#!/usr/bin/env python3
"""
Script to list shipper_postal_code values with their corresponding states
from data/demand_data_july2025_enriched.csv.
"""

import csv
from collections import defaultdict

def get_postal_codes_with_states(file_path):
    """
    Extract postal codes and map them to their states.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        Dictionary mapping postal codes to sets of states
    """
    postal_to_states = defaultdict(set)
    postal_counts = defaultdict(int)
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Check if required columns exist
            if 'shipper_postal_code' not in reader.fieldnames:
                print(f"Error: 'shipper_postal_code' column not found in {file_path}")
                return {}, {}
            
            if 'shipper_province_code' not in reader.fieldnames:
                print(f"Error: 'shipper_province_code' column not found in {file_path}")
                return {}, {}
            
            for row in reader:
                postal_code = row.get('shipper_postal_code', '') or ''
                postal_code = str(postal_code).strip()
                state = row.get('shipper_province_code', '') or ''
                state = str(state).strip()
                
                if postal_code:  # Only process non-empty postal codes
                    postal_counts[postal_code] += 1
                    if state:  # Only add state if it exists
                        postal_to_states[postal_code].add(state)
    
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return {}, {}
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return {}, {}
    
    return postal_to_states, postal_counts

if __name__ == "__main__":
    file_path = "data/demand_data_july2025_enriched.csv"
    postal_to_states, postal_counts = get_postal_codes_with_states(file_path)
    
    if not postal_to_states:
        print("No data found.")
        exit(1)
    
    # Sort by count (descending) then by postal code
    sorted_postals = sorted(
        postal_counts.items(), 
        key=lambda x: (-x[1], float(x[0]) if x[0].replace('.', '').replace('-', '').isdigit() else float('inf'))
    )
    
    print(f"Postal codes and their states in {file_path}:")
    print(f"Total unique postal codes: {len(postal_counts)}")
    print(f"Total occurrences: {sum(postal_counts.values())}")
    print("\nPostal Code | State(s) | Occurrences")
    print("-" * 70)
    
    for postal_code, count in sorted_postals:
        states = postal_to_states.get(postal_code, set())
        if states:
            states_str = ', '.join(sorted(states))
        else:
            states_str = "Unknown"
        print(f"{postal_code:12} | {states_str:20} | {count:>10}")

