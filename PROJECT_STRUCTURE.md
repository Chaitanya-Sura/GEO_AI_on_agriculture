# GEO AI Project Structure

## 📁 Project Overview
This document describes the structure and organization of the GEO AI Agricultural Analysis System.

## 🗂️ File Organization

```
GEO AI PROJECT/
├── 📄 README.md                           # Project overview and documentation
├── 📄 PROJECT_STRUCTURE.md                # This file - detailed project structure
├── 📄 requirements.txt                    # Python package dependencies
├── 📄 config.py                          # Configuration and settings management
├── 📄 app.py                             # Main Streamlit web application
├── 📄 demo.py                            # Command-line demo script
├── 📄 setup.py                           # Automated setup and installation script
├── 🛰️ satellite_collector.py             # Satellite imagery collection module
├── 🔬 soil_analyzer.py                   # Soil analysis and classification
├── 🌾 crop_recommender.py                # Crop recommendation system
├── ⚠️ deficiency_analyzer.py             # Mineral and water deficiency detection
└── 📁 docs/                              # Additional documentation (if needed)
```

## 🔧 Core Modules

### 1. Configuration (`config.py`)
- **Purpose**: Centralized configuration management
- **Key Features**:
  - API key management
  - Application settings
  - Soil analysis parameters
  - Mineral deficiency thresholds
  - Water deficiency thresholds
- **Dependencies**: `os`, `dotenv`

### 2. Satellite Data Collection (`satellite_collector.py`)
- **Purpose**: Collect satellite imagery from multiple sources
- **Key Features**:
  - Sentinel-2 satellite imagery collection
  - Landsat-8 fallback support
  - Mock data generation for demonstration
  - Terrain classification based on coordinates
- **Dependencies**: `requests`, `numpy`, `datetime`
- **APIs**: Sentinel Hub, USGS Landsat

### 3. Soil Analysis (`soil_analyzer.py`)
- **Purpose**: Analyze soil composition and health from satellite data
- **Key Features**:
  - Spectral band extraction and normalization
  - Soil indices calculation (NDVI, NDWI, BSI, SAVI, EVI)
  - Soil composition analysis (clay, sand, silt, organic matter)
  - Soil health assessment
  - Soil type classification (USDA system)
  - Soil moisture estimation
- **Dependencies**: `numpy`, `opencv-python`, `scikit-learn`
- **Outputs**: Soil type, composition, health indicators, recommendations

### 4. Crop Recommendation (`crop_recommender.py`)
- **Purpose**: Recommend optimal crops based on soil and climate conditions
- **Key Features**:
  - Comprehensive crop database with requirements
  - Machine learning-based recommendations (Random Forest)
  - Rule-based fallback system
  - Market preference integration
  - Suitability scoring and ranking
  - Detailed crop analysis and management tips
- **Dependencies**: `numpy`, `pandas`, `scikit-learn`
- **Crops**: Rice, Wheat, Maize, Cotton, Sugarcane, Pulses, Vegetables, Fruits

### 5. Deficiency Analysis (`deficiency_analyzer.py`)
- **Purpose**: Detect mineral and water deficiencies
- **Key Features**:
  - Mineral deficiency detection (N, P, K, Ca, Mg)
  - Water deficiency analysis (soil moisture, precipitation)
  - Risk assessment and scoring
  - Correction method recommendations
  - Cost estimation
  - Monitoring schedule generation
- **Dependencies**: `numpy`, `pandas`, `requests`
- **Outputs**: Deficiency report, risk assessment, recommendations

### 6. Main Application (`app.py`)
- **Purpose**: Streamlit web interface for the complete system
- **Key Features**:
  - Interactive coordinate input
  - Real-time analysis execution
  - Results visualization with charts and maps
  - Interactive deficiency analysis
  - Crop recommendation display
  - Export and reporting capabilities
- **Dependencies**: `streamlit`, `folium`, `plotly`, `pandas`
- **Interface**: Web-based, responsive design

### 7. Demo Script (`demo.py`)
- **Purpose**: Command-line demonstration of system capabilities
- **Key Features**:
  - Automated analysis pipeline
  - Console-based results display
  - System functionality testing
  - Performance demonstration
- **Dependencies**: All core modules
- **Usage**: `python demo.py`

### 8. Setup Script (`setup.py`)
- **Purpose**: Automated system setup and installation
- **Key Features**:
  - Dependency installation
  - Environment file creation
  - Module import testing
  - Demo execution
  - Setup validation
- **Dependencies**: `subprocess`, `sys`, `pathlib`
- **Usage**: `python setup.py`

## 🔄 Data Flow

```
User Input (Coordinates) 
    ↓
Satellite Data Collection
    ↓
Soil Analysis
    ↓
Crop Recommendations
    ↓
Deficiency Analysis
    ↓
Comprehensive Report
```

## 🎯 Key Features

### Satellite Imagery
- **Resolution**: 10-30 meters
- **Coverage**: Global agricultural areas
- **Sources**: Sentinel-2 (primary), Landsat-8 (fallback)
- **Bands**: Blue, Green, Red, NIR, SWIR1, SWIR2

### Soil Analysis
- **Indices**: NDVI, NDWI, BSI, SAVI, EVI
- **Composition**: Clay, Sand, Silt, Organic Matter
- **Health**: Vegetation health, Water stress, Erosion risk
- **Classification**: USDA soil texture system

### Crop Recommendations
- **Database**: 8 major crop categories
- **Factors**: Soil type, pH, moisture, temperature, nutrients
- **ML Model**: Random Forest classifier
- **Scoring**: Suitability percentage and ranking

### Deficiency Detection
- **Minerals**: Nitrogen, Phosphorus, Potassium, Calcium, Magnesium
- **Water**: Soil moisture, Precipitation, Water quality
- **Risk Assessment**: Overall risk scoring
- **Recommendations**: Correction methods and costs

## 🚀 Getting Started

### 1. Quick Start
```bash
# Clone repository
git clone <repository-url>
cd GEO_AI_PROJECT

# Run setup
python setup.py

# Run demo
python demo.py

# Run full application
streamlit run app.py
```

### 2. Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env
# Edit .env with your API keys

# Test system
python demo.py
```

## 🔑 API Requirements

### Required APIs
1. **Sentinel Hub** (Primary satellite data)
   - Client ID and Secret
   - Free tier available

2. **OpenWeatherMap** (Climate data)
   - API key required
   - Free tier: 1000 calls/day

3. **SoilGrids** (Soil data)
   - API key required
   - Free tier available

### Optional APIs
- **USGS Landsat** (Fallback satellite data)
- **Google Earth Engine** (Alternative satellite data)

## 📊 Output Formats

### Analysis Results
- **JSON**: Structured data output
- **CSV**: Tabular data export
- **PDF**: Comprehensive reports
- **Interactive Maps**: Folium-based visualization

### Data Visualization
- **Charts**: Plotly-based interactive charts
- **Maps**: Folium-based interactive maps
- **Tables**: Pandas-based data tables
- **Gauges**: Suitability and risk indicators

## 🔧 Configuration Options

### Application Settings
- `DEBUG`: Enable/disable debug mode
- `LOG_LEVEL`: Logging verbosity
- `MAX_AREA_SIZE`: Maximum analysis area (hectares)
- `IMAGE_SIZE`: Satellite image resolution

### Analysis Parameters
- `SATELLITE_RESOLUTION`: Image resolution in meters
- `SOIL_DEPTH_LAYERS`: Soil analysis depth layers
- `MINERAL_THRESHOLDS`: Deficiency detection thresholds
- `WATER_THRESHOLDS`: Water deficiency thresholds

## 🧪 Testing

### Unit Tests
- Module import testing
- Function validation
- Error handling verification

### Integration Tests
- End-to-end analysis pipeline
- Data flow validation
- API integration testing

### Demo Validation
- Complete system demonstration
- Performance benchmarking
- User experience testing

## 📈 Performance

### Processing Speed
- **Satellite Collection**: 5-30 seconds (depending on API)
- **Soil Analysis**: 2-5 seconds
- **Crop Recommendations**: 1-3 seconds
- **Deficiency Analysis**: 2-4 seconds
- **Total Pipeline**: 10-42 seconds

### Memory Usage
- **Base Memory**: ~100 MB
- **Image Processing**: +50-200 MB (depending on image size)
- **Analysis**: +20-50 MB
- **Total Peak**: ~350 MB

## 🔒 Security

### Data Protection
- API key encryption
- Secure data transmission
- Local data processing
- No sensitive data storage

### Access Control
- Environment-based configuration
- API rate limiting
- Error message sanitization
- Secure logging

## 🌐 Deployment

### Local Development
- Python 3.8+
- Virtual environment recommended
- Local file system storage

### Production Deployment
- Cloud hosting (AWS, GCP, Azure)
- Container deployment (Docker)
- Database integration (PostgreSQL)
- Load balancing and scaling

## 📚 Documentation

### Code Documentation
- Comprehensive docstrings
- Type hints (where applicable)
- Inline comments
- Module-level documentation

### User Documentation
- README with setup instructions
- API documentation
- User guides
- Troubleshooting guides

### Developer Documentation
- Architecture overview
- Module dependencies
- Data flow diagrams
- Contribution guidelines

## 🔮 Future Enhancements

### Planned Features
- Real-time monitoring
- Historical data analysis
- Machine learning model improvements
- Additional satellite data sources
- Mobile application
- API endpoints for integration

### Scalability Improvements
- Database integration
- Caching mechanisms
- Asynchronous processing
- Microservices architecture
- Cloud-native deployment

This structure provides a comprehensive foundation for agricultural analysis using satellite imagery and artificial intelligence, with clear separation of concerns and modular design for easy maintenance and extension. 