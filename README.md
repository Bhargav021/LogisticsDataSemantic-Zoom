# Supply Chain Flow Visualization Dashboard

[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/mePQERSv)

A multi-scale semantic zooming framework for visualizing high-density supply chain networks. Built with Vue 3, Deck.gl, and Mapbox GL JS.

🔗 **[Live Demo](https://dsci-554.github.io/project-team11/)**

---

## Overview

This dashboard addresses the "Hairball Effect" in supply chain visualization by implementing:

- **Semantic Zooming**: Automatically adapts visualization based on zoom level
- **Skeleton-Based Edge Bundling (SBEB)**: Reduces visual clutter by bundling similar flows
- **Multi-View Analysis**: Flow Map → Density Hexagons → Warehouse Inventory

## Features

| View | Zoom Level | Purpose |
|------|------------|---------|
| **Flow Map** | z < 6 | Bundled aggregate flows between warehouses and states |
| **Density** | 6 ≤ z < 10 | HexagonLayer showing delivery concentration |
| **Warehouse** | z ≥ 10 | Sunburst charts for inventory breakdown |

### Key Interactions
- **Click flow lines** to see route details (orders, value, categories)
- **Hover hexagons** for demand metrics by location
- **Filter by category** to focus on specific product types
- **Toggle warehouses** to isolate distribution patterns

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Framework | Vue 3 (Composition API) |
| Maps | Deck.gl + Mapbox GL JS |
| Charts | D3.js (Sunburst) |
| Styling | Bootstrap 5 |
| Build | Vite |
| Deploy | GitHub Pages |

---

## Quick Start

### Prerequisites
- Node.js 18+ 
- npm or yarn

### Installation

```bash
# Clone the repository
git clone https://github.com/DSCI-554/project-team11.git
cd project-team11

# Install dependencies
cd vue_framework
npm install

# Start development server
npm run dev
```

The app will be available at `http://localhost:5173`

### Build for Production

```bash
npm run build
```

Output will be in `vue_framework/dist/`

---

## Project Structure

```
project-team11/
├── vue_framework/
│   ├── public/
│   │   ├── demand_data_geocoded.csv      # Primary demand data (51K+ orders)
│   │   └── data/
│   │       ├── inventory_stock_levels.csv # Warehouse inventory
│   │       └── inbound_cargo_shipments.csv # Import flows
│   ├── src/
│   │   ├── pages/
│   │   │   ├── FlowMap.vue               # Main visualization
│   │   │   └── Dashboard.vue             # Landing page
│   │   ├── components/
│   │   │   ├── FlowDetailSidebar.vue     # Flow click details
│   │   │   ├── ImportDetailSidebar.vue   # Inbound cargo details
│   │   │   └── WarehouseSunburst.vue     # Inventory chart
│   │   ├── composables/
│   │   │   ├── useDataLoader.js          # Demand data aggregation
│   │   │   ├── useBundleWorker.js        # Web Worker interface
│   │   │   ├── useInventoryLoader.js     # Inventory data
│   │   │   ├── useInboundLoader.js       # Import data
│   │   │   └── useMapColors.js           # Color schemes
│   │   └── workers/
│   │       └── bundleWorker.js           # SBEB algorithm
│   └── vite.config.js
├── data/                                  # Raw data files
└── SUBMISSION.md                          # Project metadata
```

---

## Data

### Demand Data
- **51,371 e-commerce orders** from July 2025
- Fields: coordinates, quantity, USD value, 3-level categories, states
- Aggregated into **202 warehouse-to-state flows**

### Warehouses
| ID | Location | Orders | Share |
|----|----------|--------|-------|
| CA | California | 27,071 | 52.7% |
| NJ | New Jersey | 17,128 | 33.3% |
| TX | Texas | 4,300 | 8.4% |
| IL | Illinois | 2,872 | 5.6% |

---

## Key Insights

1. **Cross-Country Inefficiency**: California ships 1,627 orders to Florida despite NJ being 1,400 miles closer
2. **Inventory Mismatch**: Apparel demand is high on both coasts, but CA holds 38% vs NJ's 24%
3. **Recommendation**: Rebalance 20-30% of Apparel stock to NJ to reduce delivery times from 5-7 days to 2-3 days

---

## Team

| Member | Email | Contributions |
|--------|-------|---------------|
| Songmao Li | songmaol@usc.edu | Vue implementation, SBEB algorithm, data engineering |
| Kaixuan Qu | kaixuanq@usc.edu | Paper writing, semantic zooming research |
| Bhargav Limbasia | blimbsdi@usc.edu | HexagonLayer, DeckGL integration |
| Kara Sun | karasun@usc.edu | Related work, code integration, presentation |

---

## Artifacts

- 📄 [Paper (Overleaf)](https://www.overleaf.com/read/ptpzkrjwqpkk#c31b2c)
- 🎥 [YouTube Demo](https://youtu.be/TaCHIX6fUY0)
- 📊 [Presentation Slides](https://docs.google.com/presentation/d/1ObxQXyJtixsxb0eFiCu6U0jp-7D_ivSmVgcUqWRU6Lc/edit?usp=sharing)

---

## License

DSCI 554 - USC Viterbi School of Engineering
