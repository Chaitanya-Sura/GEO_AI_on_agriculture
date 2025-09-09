# GEO AI - Satellite-Based Agricultural Analysis System

## Overview
This project uses artificial intelligence and satellite imagery to analyze soil conditions, recommend optimal crops, and detect mineral and water deficiencies in agricultural areas.

## Features
- **Satellite Imagery Collection**: Automated collection of high-resolution satellite images
- **Soil Analysis**: AI-powered soil composition and health assessment
- **Crop Recommendations**: Data-driven suggestions for optimal crop selection
- **Deficiency Detection**: Identification of mineral and water deficiencies
- **Interactive Maps**: Visual representation of analysis results
- **Real-time Monitoring**: Continuous monitoring of agricultural conditions

## Installation
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables (see `.env.example`)
4. Run the application: `streamlit run app.py`

## Usage
1. Enter coordinates or select area on map
2. System collects satellite imagery
3. AI analyzes soil conditions
4. Receive crop recommendations
5. View deficiency analysis and recommendations

## Technologies Used
- Python, Streamlit, OpenCV
- Satellite APIs (Sentinel, Landsat)
- Machine Learning (scikit-learn)
- Geospatial Analysis (rasterio, geopandas)
- Data Visualization (plotly, folium)

## API Keys Required
- Sentinel Hub API (for satellite imagery)
- OpenWeatherMap API (for weather data)
- SoilGrids API (for soil data)

## License
MIT License 