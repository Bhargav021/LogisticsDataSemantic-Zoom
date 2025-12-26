# Arc Map Visualization Feature

## Overview

The Arc Map visualization provides an interactive 3D map showing the flow of outbound shipments from warehouse locations to customer addresses. This feature uses deck.gl and Mapbox GL to create beautiful arc visualizations that help understand demand patterns and distribution networks.

## Features

### Interactive Visualization
- **3D Arc Rendering**: Smooth, animated arcs showing the flow from warehouses to customers
- **Dynamic Coloring**: Color-code arcs by volume, distance, or product category
- **Adjustable Parameters**: Control arc width, opacity, and sample size
- **Location Markers**: 
  - Red markers indicate warehouse locations (sources)
  - Green markers indicate customer destinations (targets)
  - Marker sizes reflect the volume of shipments

### Data Controls

#### Sample Size
Control the number of routes displayed on the map:
- 500 Routes
- 1,000 Routes
- 2,000 Routes
- 5,000 Routes
- 10,000 Routes

*Note: Larger sample sizes may impact performance*

#### Arc Color Modes
- **By Volume**: Red (high volume) to blue (low volume)
- **By Distance**: Yellow (long distance) to green (short distance)
- **By Category**: Different colors for each product category:
  - Apparel & Accessories: Red
  - Electronics: Light Blue
  - Hardware: Yellow
  - Business & Industrial: Green
  - Unknown: Gray
- **Single Color**: Cyan for all arcs

#### Visual Adjustments
- **Arc Width**: Adjust the thickness of the arc lines (1-10)
- **Arc Opacity**: Control transparency of arcs (10%-100%)

## Data Processing

### Postal Code to Coordinates
The application uses pre-geocoded data with accurate latitude/longitude coordinates:

1. **Direct Coordinates**: All data uses real coordinates from ZIP code database
2. **Warehouse Mapping**: Known warehouse locations accurately mapped
3. **Haversine Distance**: Real geographic distances calculated using great-circle formula

### Data Source
The visualization processes data from `demand_data_geocoded.csv`, which includes:
- `shipper_lat`, `shipper_lon`: Warehouse coordinates
- `shipto_lat`, `shipto_lon`: Customer destination coordinates
- `shipper_postal_code`: Warehouse postal code
- `shipto_postal_code`: Customer postal code
- `quantity`: Shipment volume
- `category_lvl1`: Product category
- `shipper_geocode_method`, `shipto_geocode_method`: Geocoding quality indicators

## Technical Implementation

### Technologies Used
- **Vue 3**: Component framework
- **deck.gl**: WebGL-powered visualization framework
- **Mapbox GL**: Map rendering and interaction
- **Bootstrap 5**: UI components and styling

### Key Components

#### ArcLayer
Renders the shipping routes as curved arcs between source and target locations.

#### ScatterplotLayer
Displays circular markers for:
- Warehouse locations (sources)
- Customer destinations (targets)

### Map Configuration
- **Base Style**: Dark theme for better arc visibility
- **Initial View**: Centered on United States
- **Initial Zoom**: 3.5 (continental view)
- **Pitch**: 45° (3D perspective)

## Usage Instructions

### Accessing the Arc Map
1. Navigate to the dashboard
2. Click the "View Arc Map" button in the featured section
3. Or use the navigation menu: Arc Map

### Interacting with the Map
- **Pan**: Click and drag to move around the map
- **Zoom**: Scroll or use the +/- controls
- **Rotate**: Right-click and drag (or Ctrl+drag)
- **Tilt**: Drag up/down with right mouse button

### Optimizing Performance
For best performance:
- Start with smaller sample sizes (500-1,000)
- Use lower opacity for dense visualizations
- Close other browser tabs if experiencing lag

## Future Enhancements

### Potential Improvements
1. ~~**Full Geocoding**~~: ✅ Complete - using real coordinates from ZIP database
2. **Filtering**: Add filters for:
   - Date ranges
   - Product categories
   - Specific warehouses or regions
   - Volume thresholds
3. **Aggregation**: Group multiple shipments between same locations
4. **Analytics Panel**: Display statistics about:
   - Top shipping routes
   - Average distances
   - Volume by region
5. **Animation**: Animate the flow of shipments over time
6. **Tooltips**: Show detailed information on hover
7. **Export**: Export visualization as image or data

### Data Considerations
- The current implementation samples the first 10,000 records from the CSV
- For production use, consider implementing server-side data processing
- Large datasets may benefit from data aggregation before visualization

## Mapbox Token

The current implementation uses a demo Mapbox token. For production use:

1. Sign up for a free account at [mapbox.com](https://www.mapbox.com)
2. Create an access token
3. Replace the token in `ArcMap.vue`:

```javascript
const MAPBOX_TOKEN = 'your-token-here';
```

Free tier includes:
- 50,000 map loads per month
- Sufficient for most development and small-scale production use

## Troubleshooting

### Map Not Loading
- Check browser console for errors
- Verify Mapbox token is valid
- Ensure internet connection for loading map tiles

### Data Not Appearing
- Verify `demand_data_july2025.csv` is in the `public/` folder
- Check browser console for CSV parsing errors
- Ensure CSV format matches expected structure

### Performance Issues
- Reduce sample size
- Lower arc opacity
- Use a more powerful device
- Close unnecessary browser tabs

## Browser Compatibility

Recommended browsers:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

WebGL support required for deck.gl visualizations.

## Contact & Support

For questions or issues related to the Arc Map feature, please refer to the main project documentation or contact the development team.



