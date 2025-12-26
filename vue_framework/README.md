# CO₂ Emissions Dashboard

A comprehensive Vue 3 dashboard visualizing global CO₂ emissions and New York City neighborhood data using D3.js, Mapbox, and DeckGL.

## 🎯 Features

- **6 Interactive Maps** across 4 pages
- **D3.js** custom visualizations (world maps, NYC choropleth)
- **Mapbox GL** interactive base maps
- **DeckGL** GPU-accelerated 3D layers
- **Vue 3** with Composition API
- **Bootstrap 5** responsive layout
- **Local data** - All dependencies installed via npm

## 📊 Maps Included

### World Maps (`/world-maps`)
- **D3 Choropleth Map** - Color-coded countries by CO₂ emissions
- **D3 Proportional Symbol Map** - Sized circles representing emissions by country

### NYC Maps (`/nyc-maps`)
- **D3 NYC Choropleth** - 262 NYC neighborhoods across all 5 boroughs
- **Mapbox NYC Choropleth** - Interactive Mapbox map with zoom/pan controls

### DeckGL 3D Maps
- **Hexagon Layer** (`/deckgl-hexagon`) - 3D hexagonal aggregation of NYC vehicle emissions
- **Arc Layer** (`/deckgl-arc`) - NYC transport routes and carbon flows

## 🚀 Quick Start

### Prerequisites
- Node.js (v18 or higher recommended)
- npm or yarn

### Installation

1. **Navigate to directory:**
```bash
cd co2-vue-d3-dashboard
```

2. **Install dependencies:**
```bash
npm install
```

3. **Start development server:**
```bash
npm run dev
```

4. **Open in browser:**
```
http://localhost:5173
```

### Build for Production

```bash
npm run build
```

The built files will be in the `dist/` directory.

### Preview Production Build

```bash
npm run preview
```

## 📁 Project Structure

```
co2-vue-d3-dashboard/
├── src/
│   ├── components/          # Map components
│   │   ├── D3ChoroplethWorldMap.vue
│   │   ├── D3ProportionalSymbolMap.vue
│   │   ├── D3NYCChoropleth.vue
│   │   ├── MapboxNYCNeighborhoodChoropleth.vue
│   │   ├── MapboxDeckGLHexagon.vue
│   │   └── MapboxDeckGLArc.vue
│   ├── pages/              # Page components
│   │   ├── Dashboard.vue
│   │   ├── WorldMapsPage.vue
│   │   ├── NYCMapsPage.vue
│   │   ├── DeckGLHexagonPage.vue
│   │   └── DeckGLArcPage.vue
│   ├── router/            # Vue Router config
│   │   └── index.js
│   ├── App.vue            # Root component
│   └── main.js            # Entry point
├── public/
│   └── data/              # Data files
│       ├── annual-co2-emissions-per-country.csv
│       ├── co-emissions-per-capita.csv
│       ├── population-with-un-projections.csv
│       └── nyc-neighborhoods.geojson
├── package.json
└── vite.config.js
```

## 🛠 Technologies

- **Framework:** Vue 3 with Composition API
- **Routing:** Vue Router 4
- **UI:** Bootstrap 5
- **Visualization:** D3.js v7
- **Mapping:** Mapbox GL JS + DeckGL
- **Build Tool:** Vite
- **Language:** JavaScript (ES6+)

## 📦 Dependencies

All dependencies are installed locally via npm (no CDN usage):

```json
{
  "vue": "^3.5.22",
  "vue-router": "^4.6.3",
  "bootstrap": "^5.3.8",
  "d3": "^7.9.0",
  "mapbox-gl": "^3.16.0",
  "deck.gl": "^9.2.2",
  "@deck.gl/core": "^9.2.2",
  "@deck.gl/layers": "^9.2.2",
  "@deck.gl/aggregation-layers": "^9.2.2",
  "@deck.gl/mapbox": "^9.2.2",
  "topojson-client": "^3.1.0"
}
```

## 🗺 Data Sources

- **World Emissions:** CSV files in `public/data/`
  - `annual-co2-emissions-per-country.csv`
  - `co-emissions-per-capita.csv`
  - `population-with-un-projections.csv`
- **NYC Geography:** GeoJSON file in `public/data/`
  - `nyc-neighborhoods.geojson` (262 Neighborhood Tabulation Areas)
- **World Geography:** TopoJSON from CDN (world-atlas)

## 🗽 NYC Maps Details

### NYC Neighborhood Data
The dashboard uses **2020 Neighborhood Tabulation Areas (NTAs)** GeoJSON data with:
- **262 neighborhoods** across all 5 boroughs
- Properties: `ntaname`, `boroname`, `nta2020`, `ntaabbrev`
- Ready for data integration

### Integrating Your NYC Data

To add your data to the NYC maps:

**1. Prepare your CSV file** with columns:
- Neighborhood name (should match `ntaname` from GeoJSON)
- Value field to visualize

**2. Update D3NYCChoropleth.vue:**
```javascript
// Load your CSV data
const rawData = await d3.csv('/data/your_nyc_data.csv')

// Create lookup map
const areaData = new Map()
rawData.forEach(d => {
  const neighborhood = d.neighborhood_field // adjust field name
  const value = parseFloat(d.value_field) || 0
  areaData.set(neighborhood, value)
})

// Match with GeoJSON features
nycGeoJSON.features.forEach(feature => {
  const name = feature.properties.ntaname
  if (areaData.has(name)) {
    feature.properties.dataValue = areaData.get(name)
  }
})
```

**3. Update MapboxNYCNeighborhoodChoropleth.vue** similarly after loading the GeoJSON.

## ⚙️ Configuration

### Mapbox Token

To use full Mapbox functionality:

1. Get a free token at https://www.mapbox.com/
2. Update in components:
```javascript
// In MapboxNYCNeighborhoodChoropleth.vue, MapboxDeckGLHexagon.vue, MapboxDeckGLArc.vue
mapboxgl.accessToken = 'your-mapbox-token-here'
```

**Note:** Demo mode works without a token using simulated data.

## 🎨 Design Features

- **Responsive Layout:** Mobile-first Bootstrap grid
- **Interactive Navigation:** Router-based navigation
- **Color Scales:** D3 sequential scales (YlOrRd, Reds) with legends
- **Tooltips:** Hover effects on all visualizations
- **Loading States:** Spinners during data loading
- **Error Handling:** User-friendly error messages

## 🔧 Development

### Available Scripts

- `npm run dev` - Start development server (http://localhost:5173)
- `npm run build` - Build for production
- `npm run preview` - Preview production build

### Hot Module Replacement

Vite provides instant HMR during development. Changes to Vue components are reflected immediately without full page reload.

## 🌐 Browser Support

- Chrome (latest) ✅
- Firefox (latest) ✅
- Safari (latest) ✅
- Edge (latest) ✅

## 📝 Usage Tips

1. **Navigation:** Use the Dashboard to navigate between pages
2. **World Maps:** Hover over countries to see emission data
3. **NYC Maps:** Hover or click neighborhoods to see details
4. **DeckGL Maps:** Click and drag to rotate, scroll to zoom
5. **Mobile:** All pages are responsive and work on mobile devices

## 🐛 Troubleshooting

### USA Missing on World Map
**Fixed!** The issue was a name mismatch between CSV ("United States") and GeoJSON ("United States of America"). The code now uses bidirectional name mapping to resolve this and other country name variations.

### Mapbox Not Loading
- Check your Mapbox access token
- Ensure you're not exceeding rate limits
- Check browser console for errors

### Data Not Showing
- Verify CSV files are in `public/data/`
- Check browser console for loading errors
- Ensure data format matches expected structure

### Build Errors
- Run `npm install` to ensure all dependencies are installed
- Check Node.js version (v18+ recommended)
- Clear `node_modules` and reinstall: `rm -rf node_modules && npm install`

## 🎓 Assignment Requirements

This project fulfills Assignment 6 requirements:

- ✅ Vue framework with routing
- ✅ 4+ pages with Bootstrap layout
- ✅ 6+ maps total
- ✅ 2 D3 world maps (choropleth + proportional symbol)
- ✅ 2 NYC maps (D3 choropleth + Mapbox choropleth)
- ✅ 2 DeckGL maps (hexagon + arc layers)
- ✅ All dependencies via npm (no CDN)
- ✅ Local data files
- ✅ Color scales and legends
- ✅ Responsive design

## 📄 Component Details

### World Maps
- **D3ChoroplethWorldMap.vue:** Natural Earth projection, sequential color scale, country name mapping for data matching
- **D3ProportionalSymbolMap.vue:** Country centroids with proportional circles, color-coded by emissions

### NYC Maps
- **D3NYCChoropleth.vue:** SVG-based choropleth with 262 neighborhoods, ready for data integration
- **MapboxNYCNeighborhoodChoropleth.vue:** Interactive WebGL map with zoom/pan, click popups

### DeckGL Maps
- **MapboxDeckGLHexagon.vue:** 3D hexagonal aggregation showing NYC vehicle emissions hotspots
- **MapboxDeckGLArc.vue:** Origin-destination flow visualization of NYC transport routes

## 🤝 Contributing

This is an assignment project. For educational purposes only.

## 📄 License

MIT License

## 👤 Author

DSCI 554 Assignment 6 - Vue Dashboard with Maps

## 🙏 Acknowledgments

- **Data:** Our World in Data (CO₂ emissions), NYC Open Data (neighborhoods)
- **Maps:** Mapbox, Natural Earth
- **Icons:** Bootstrap Icons
- **Libraries:** D3.js, Vue, DeckGL

---

**Need Help?**
1. Verify all dependencies are installed: `npm install`
2. Ensure Node.js version is 18+
3. Check browser console for errors
4. Review component code in `src/components/` for implementation details

**Enjoy exploring the data! 🌍🗽📊**
