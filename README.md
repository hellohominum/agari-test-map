# MapLibre Local Africa Map

This project displays an interactive map of Africa using locally hosted GeoJSON data and MapLibre GL JS.

## Prerequisites

- Python 3 (for running a simple HTTP server)
- Modern web browser with JavaScript enabled

## Setup

1. **Start Local Server**:
   Browsers block direct file access due to CORS. You must run a local server.
   Open a terminal in this directory and run:

   ```bash
   python3 -m http.server 8080
   ```

2. **View Map**:
   Open your browser and navigate to:
   [http://localhost:8080](http://localhost:8080)

## Features

- **Geographic Coverage**: 55 sovereign African countries with provinces/states
- **Zoom Constraints**:
  - Min Zoom: 1.5 (continental view including Cape Verde and Mauritius)
  - Max Zoom: 6 (province level detail)
- **Labels**:
  - Country names visible at all zoom levels
  - Province/state names fade in from zoom level 5+
- **Water Features**: Lakes and rivers from Natural Earth data
- **Styling**: Google Maps-inspired color scheme with smooth border transitions

## Data Sources & Licenses

### Geographic Data
All geographic boundary and water data is sourced from **Natural Earth**:

- **Natural Earth** - Free vector and raster map data at 1:10m, 1:50m, and 1:110m scales
  - Website: https://www.naturalearthdata.com/
  - License: **Public Domain** (CC0 1.0 Universal)
  - Data Used:
    - `ne_10m_admin_0_sovereignty` (Country boundaries)
    - `ne_10m_admin_1_states_provinces` (Province/state boundaries)
    - `ne_10m_lakes` (Lake features)
    - `ne_10m_rivers_lake_centerlines` (River features)
  - Attribution: "Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com."

### Software Libraries

- **MapLibre GL JS** (v4.7.1)
  - License: **BSD 3-Clause License**
  - Website: https://maplibre.org/
  - Copyright: MapLibre contributors
  - Used via CDN: https://unpkg.com/maplibre-gl@4.7.1/

## Attribution Requirements

When using or distributing this map:

1. **Natural Earth Attribution** (recommended but not required):
   ```
   Map data © Natural Earth (public domain)
   ```

2. **MapLibre Attribution** (required by BSD license):
   ```
   Mapping library © MapLibre contributors
   ```

## License

This project's code and configuration files are provided as-is for use with the data sources listed above. Please respect the individual licenses of the data sources and libraries used.

## Notes

- All geographic data is stored locally in GeoJSON format
- Province names have been normalized to match standardized naming conventions
- The map uses system fonts (Arial) and does not require external font services
- Morocco and Western Sahara boundaries are merged with a distinct border line overlay
