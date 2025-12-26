#!/usr/bin/env python3
"""
Script to unify postal codes by state:
- CA -> 91789
- TX -> 77064
- Other states -> most common postal code in that state
- Postal codes with < 1000 occurrences -> 77064
- Convert all to integers
"""

import csv
from collections import Counter, defaultdict

def analyze_current_distribution(file_path):
    """Analyze current postal code and state distribution."""
    state_to_postals = defaultdict(Counter)
    postal_counts = Counter()
    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            postal_code = str(row.get('shipper_postal_code', '') or '').strip()
            state = str(row.get('shipper_province_code', '') or '').strip()
            
            if postal_code and state:
                state_to_postals[state][postal_code] += 1
                postal_counts[postal_code] += 1
    
    return state_to_postals, postal_counts

def create_state_mapping(state_to_postals, postal_counts):
    """Create mapping of states to their target postal codes."""
    state_mapping = {}
    
    # Special cases
    state_mapping['CA'] = '91789'
    state_mapping['TX'] = '77064'
    
    # For other states, use most common postal code
    for state, postals in state_to_postals.items():
        if state not in state_mapping:
            if postals:
                most_common = postals.most_common(1)[0][0]
                # Convert to integer string (remove .0)
                most_common_int = str(int(float(most_common))) if most_common.replace('.', '').isdigit() else most_common
                state_mapping[state] = most_common_int
    
    return state_mapping

def unify_postal_codes(input_file, output_file):
    """Unify postal codes according to rules."""
    print("Analyzing current distribution...")
    state_to_postals, postal_counts = analyze_current_distribution(input_file)
    
    print("\nCurrent state distribution:")
    for state, postals in sorted(state_to_postals.items()):
        if postals:
            most_common = postals.most_common(1)[0]
            print(f"  {state}: {most_common[0]} ({most_common[1]} occurrences)")
    
    print("\nCreating state mapping...")
    state_mapping = create_state_mapping(state_to_postals, postal_counts)
    
    print("\nState to postal code mapping:")
    for state, postal in sorted(state_mapping.items()):
        print(f"  {state} -> {postal}")
    
    # Identify postal codes with < 1000 occurrences
    low_count_postals = {code: count for code, count in postal_counts.items() if count < 1000}
    print(f"\nPostal codes with < 1000 occurrences (will be changed to 77064): {len(low_count_postals)}")
    for code, count in sorted(low_count_postals.items(), key=lambda x: -x[1]):
        print(f"  {code}: {count} occurrences")
    
    # Process the file
    print(f"\nProcessing {input_file}...")
    rows_processed = 0
    changes_made = 0
    
    with open(input_file, 'r', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames
        if not fieldnames:
            print("Error: Could not read fieldnames from CSV file")
            return
        
        # Read all rows into memory
        rows = list(reader)
    
    # Now write to output file
    with open(output_file, 'w', encoding='utf-8', newline='') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for row in rows:
            rows_processed += 1
            original_postal = str(row.get('shipper_postal_code', '') or '').strip()
            state = str(row.get('shipper_province_code', '') or '').strip()
            
            if original_postal:
                new_postal = None
                
                # Check if postal code has < 1000 occurrences -> change to 77064
                if original_postal in low_count_postals:
                    new_postal = '77064'
                # Otherwise, use state mapping
                elif state in state_mapping:
                    new_postal = state_mapping[state]
                # If state not found but postal code exists, check if it needs to be bundled
                elif postal_counts.get(original_postal, 0) < 1000:
                    new_postal = '77064'
                else:
                    # Keep original but convert to integer
                    try:
                        new_postal = str(int(float(original_postal)))
                    except (ValueError, TypeError):
                        new_postal = original_postal
                
                if new_postal and new_postal != original_postal:
                    row['shipper_postal_code'] = new_postal
                    changes_made += 1
                elif new_postal:
                    # Convert to integer even if same
                    try:
                        row['shipper_postal_code'] = str(int(float(original_postal)))
                    except (ValueError, TypeError):
                        pass
            else:
                # If no postal code but has state, assign based on state
                if state in state_mapping:
                    row['shipper_postal_code'] = state_mapping[state]
                    changes_made += 1
            
            writer.writerow(row)
    
    print(f"\nProcessing complete!")
    print(f"  Rows processed: {rows_processed:,}")
    print(f"  Changes made: {changes_made:,}")
    print(f"  Output saved to: {output_file}")

if __name__ == "__main__":
    # Use the vue_framework/public directory
    input_file = "vue_framework/public/demand_data_july2025_enriched.csv"
    output_file = "vue_framework/public/demand_data_july2025_enriched.csv"
    
    print("="*60)
    print("POSTAL CODE UNIFICATION SCRIPT")
    print("="*60)
    print(f"\nInput file: {input_file}")
    print(f"Output file: {output_file}")
    print("\nRules:")
    print("  - CA -> 91789")
    print("  - TX -> 77064")
    print("  - Other states -> most common postal code in that state")
    print("  - Postal codes with < 1000 occurrences -> 77064")
    print("  - All postal codes converted to integers")
    print("="*60)
    
    unify_postal_codes(input_file, output_file)
