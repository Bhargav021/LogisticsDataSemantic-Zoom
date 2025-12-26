#!/usr/bin/env python3
"""
Smart geocoding with multiple fallback strategies.
Priority: ZIP > State/Province > Drop
"""

import csv
import sys
from collections import defaultdict

ZIP_DB_FILE = 'data/uszipcode.csv'
DEMAND_FILE = 'data/demand_data_july2025.csv'
OUTPUT_FILE = 'data/demand_data_geocoded.csv'

print("SMART GEOCODING WITH FALLBACKS\n" + "="*60)

# Load ZIP database
print("[1/4] Loading ZIP database...")
zip_coords = {}
state_centers = defaultdict(lambda: {'lat': [], 'lon': []})

with open(ZIP_DB_FILE, 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    for row in reader:
        zip_code = row['postal code'].strip()
        state = row['admin code1'].strip().upper()
        try:
            lat = float(row['latitude'])
            lon = float(row['longitude'])
            zip_coords[zip_code] = {'lat': lat, 'lon': lon}
            state_centers[state]['lat'].append(lat)
            state_centers[state]['lon'].append(lon)
        except (ValueError, KeyError):
            continue

# Calculate state centers (average of all ZIP coords in state)
state_coords = {}
for state, coords in state_centers.items():
    state_coords[state] = {
        'lat': sum(coords['lat']) / len(coords['lat']),
        'lon': sum(coords['lon']) / len(coords['lon'])
    }

print(f"  Loaded {len(zip_coords):,} ZIP codes")
print(f"  Computed {len(state_coords)} state centers")

# State name normalization
STATE_NORMALIZE = {
    'ALABAMA': 'AL', 'ALASKA': 'AK', 'ARIZONA': 'AZ', 'ARKANSAS': 'AR',
    'CALIFORNIA': 'CA', 'COLORADO': 'CO', 'CONNECTICUT': 'CT', 'DELAWARE': 'DE',
    'FLORIDA': 'FL', 'GEORGIA': 'GA', 'HAWAII': 'HI', 'IDAHO': 'ID',
    'ILLINOIS': 'IL', 'INDIANA': 'IN', 'IOWA': 'IA', 'KANSAS': 'KS',
    'KENTUCKY': 'KY', 'LOUISIANA': 'LA', 'MAINE': 'ME', 'MARYLAND': 'MD',
    'MASSACHUSETTS': 'MA', 'MICHIGAN': 'MI', 'MINNESOTA': 'MN', 'MISSISSIPPI': 'MS',
    'MISSOURI': 'MO', 'MONTANA': 'MT', 'NEBRASKA': 'NE', 'NEVADA': 'NV',
    'NEW HAMPSHIRE': 'NH', 'NEW JERSEY': 'NJ', 'NEW MEXICO': 'NM', 'NEW YORK': 'NY',
    'NORTH CAROLINA': 'NC', 'NORTH DAKOTA': 'ND', 'OHIO': 'OH', 'OKLAHOMA': 'OK',
    'OREGON': 'OR', 'PENNSYLVANIA': 'PA', 'RHODE ISLAND': 'RI', 'SOUTH CAROLINA': 'SC',
    'SOUTH DAKOTA': 'SD', 'TENNESSEE': 'TN', 'TEXAS': 'TX', 'UTAH': 'UT',
    'VERMONT': 'VT', 'VIRGINIA': 'VA', 'WASHINGTON': 'WA', 'WEST VIRGINIA': 'WV',
    'WISCONSIN': 'WI', 'WYOMING': 'WY', 'DISTRICT OF COLUMBIA': 'DC'
}

# Known warehouse locations (the "7305.0" issue)
WAREHOUSE_COORDS = {
    '7305.0': {'lat': 40.7357, 'lon': -74.1724, 'name': 'Newark, NJ'},  # Based on NJ warehouse
    '91789.0': {'lat': 34.0206, 'lon': -117.8647, 'name': 'Walnut, CA'},
    '77064.0': {'lat': 29.919, 'lon': -95.5569, 'name': 'Houston, TX'},
    '60440.0': {'lat': 41.5894, 'lon': -88.0423, 'name': 'Joliet, IL'},
    '92408.0': {'lat': 34.1083, 'lon': -117.377, 'name': 'San Bernardino, CA'},
    '30096.0': {'lat': 33.9526, 'lon': -84.2182, 'name': 'Duluth, GA'},
    '97230.0': {'lat': 45.5535, 'lon': -122.4309, 'name': 'Portland, OR'},
}

def normalize_state(state_str):
    """Normalize state name/code to 2-letter code"""
    if not state_str or pd.isna(state_str):
        return None
    s = str(state_str).strip().upper()
    if len(s) == 2:
        return s
    return STATE_NORMALIZE.get(s)

def geocode_location(postal_code, province_code, location_type):
    """
    Geocode with fallback hierarchy:
    1. Exact ZIP match
    2. Known warehouse location (for weird codes like 7305.0)
    3. 5-digit ZIP match
    4. State center (from province code)
    5. None (will be dropped)
    """
    method = None
    
    # Clean inputs
    zip_str = str(postal_code).strip().split('.')[0] if postal_code else ''
    state = normalize_state(province_code)
    
    # Strategy 1: Check known warehouses (for shipper locations)
    if location_type == 'shipper' and postal_code in WAREHOUSE_COORDS:
        coords = WAREHOUSE_COORDS[postal_code]
        return coords['lat'], coords['lon'], 'warehouse_lookup'
    
    # Strategy 2: Exact ZIP match
    if zip_str and zip_str in zip_coords:
        return zip_coords[zip_str]['lat'], zip_coords[zip_str]['lon'], 'zip_exact'
    
    # Strategy 3: 5-digit ZIP
    if zip_str and len(zip_str) >= 5:
        zip_5 = zip_str[:5]
        if zip_5 in zip_coords:
            return zip_coords[zip_5]['lat'], zip_coords[zip_5]['lon'], 'zip_5digit'
    
    # Strategy 4: State center fallback
    if state and state in state_coords:
        return state_coords[state]['lat'], state_coords[state]['lon'], 'state_center'
    
    # Strategy 5: Can't geocode
    return None, None, 'failed'

# Process demand data
print("\n[2/4] Processing demand data...")

import pandas as pd
pd.isna = lambda x: x is None or (isinstance(x, float) and pd.isnull(x)) or x == ''

total_rows = 0
geocoded = {'shipper': 0, 'shipto': 0}
methods = {'shipper': defaultdict(int), 'shipto': defaultdict(int)}
dropped_rows = 0

with open(DEMAND_FILE, 'r', encoding='utf-8-sig') as infile, \
     open(OUTPUT_FILE, 'w', newline='', encoding='utf-8-sig') as outfile:
    
    reader = csv.DictReader(infile)
    original_fieldnames = [f.strip() for f in reader.fieldnames if f is not None]
    
    fieldnames = original_fieldnames + ['shipper_lat', 'shipper_lon', 'shipto_lat', 'shipto_lon', 
                                         'shipper_geocode_method', 'shipto_geocode_method']
    writer = csv.DictWriter(outfile, fieldnames=fieldnames, extrasaction='ignore')
    writer.writeheader()
    
    for row in reader:
        total_rows += 1
        clean_row = {k.strip(): v for k, v in row.items() if k is not None}
        
        # Geocode shipper
        shipper_lat, shipper_lon, shipper_method = geocode_location(
            clean_row.get('shipper_postal_code'),
            clean_row.get('shipper_province_code'),
            'shipper'
        )
        
        # Geocode shipto
        shipto_lat, shipto_lon, shipto_method = geocode_location(
            clean_row.get('shipto_postal_code'),
            clean_row.get('shipto_province_code'),
            'shipto'
        )
        
        # Drop rows where we can't geocode both ends
        if shipper_lat is None or shipto_lat is None:
            dropped_rows += 1
            continue
        
        # Track success
        geocoded['shipper'] += 1
        geocoded['shipto'] += 1
        methods['shipper'][shipper_method] += 1
        methods['shipto'][shipto_method] += 1
        
        # Add to row
        clean_row['shipper_lat'] = shipper_lat
        clean_row['shipper_lon'] = shipper_lon
        clean_row['shipto_lat'] = shipto_lat
        clean_row['shipto_lon'] = shipto_lon
        clean_row['shipper_geocode_method'] = shipper_method
        clean_row['shipto_geocode_method'] = shipto_method
        
        writer.writerow(clean_row)
        
        if total_rows % 10000 == 0:
            print(f"  Processed {total_rows:,} rows, kept {total_rows - dropped_rows:,}, dropped {dropped_rows:,}")

print("\n[3/4] Geocoding complete!")
print(f"\nTotal rows: {total_rows:,}")
print(f"Rows with both coords: {total_rows - dropped_rows:,} ({(total_rows-dropped_rows)/total_rows*100:.1f}%)")
print(f"Dropped rows: {dropped_rows:,} ({dropped_rows/total_rows*100:.1f}%)")

print("\n[4/4] Geocoding method breakdown:")
print("\nShipper (warehouse) methods:")
for method, count in sorted(methods['shipper'].items(), key=lambda x: -x[1]):
    print(f"  {method:20s}: {count:6,} ({count/geocoded['shipper']*100:5.1f}%)")

print("\nShipto (customer) methods:")
for method, count in sorted(methods['shipto'].items(), key=lambda x: -x[1]):
    print(f"  {method:20s}: {count:6,} ({count/geocoded['shipto']*100:5.1f}%)")

print(f"\nOutput: {OUTPUT_FILE}")
print("="*60)

