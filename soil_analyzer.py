import numpy as np
import cv2
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd
from config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SoilAnalyzer:
    def __init__(self):
        self.config = Config()
        self.scaler = StandardScaler()
        
    def analyze_soil_from_imagery(self, satellite_data):
        """
        Analyze soil composition and health from satellite imagery
        """
        try:
            logger.info("Starting soil analysis from satellite imagery")
            
            # Extract relevant bands for soil analysis
            soil_bands = self._extract_soil_bands(satellite_data)
            
            # Calculate soil indices
            soil_indices = self._calculate_soil_indices(soil_bands)
            
            # Analyze soil composition
            soil_composition = self._analyze_soil_composition(soil_bands)
            
            # Detect soil health indicators
            soil_health = self._analyze_soil_health(soil_indices)
            
            # Classify soil type
            soil_type = self._classify_soil_type(soil_composition, soil_indices)
            
            # Estimate soil moisture
            soil_moisture = self._estimate_soil_moisture(soil_bands)
            
            analysis_result = {
                "soil_type": soil_type,
                "composition": soil_composition,
                "health_indicators": soil_health,
                "moisture_content": soil_moisture,
                "indices": soil_indices,
                "recommendations": self._generate_soil_recommendations(soil_composition, soil_health, soil_moisture)
            }
            
            logger.info("Soil analysis completed successfully")
            return analysis_result
            
        except Exception as e:
            logger.error(f"Error in soil analysis: {e}")
            return self._generate_mock_soil_analysis()
    
    def _extract_soil_bands(self, satellite_data):
        """
        Extract and preprocess relevant spectral bands for soil analysis
        """
        try:
            # Extract bands: Blue (B02), Green (B03), Red (B04), NIR (B08), SWIR1 (B11), SWIR2 (B12)
            bands = satellite_data["data"]
            
            # Normalize bands to 0-1 range
            normalized_bands = {}
            for i, band_name in enumerate(satellite_data["bands"]):
                band_data = bands[:, :, i]
                normalized_bands[band_name] = (band_data - band_data.min()) / (band_data.max() - band_data.min() + 1e-8)
            
            return normalized_bands
            
        except Exception as e:
            logger.error(f"Error extracting soil bands: {e}")
            # Return mock bands if extraction fails
            return self._generate_mock_bands()
    
    def _calculate_soil_indices(self, soil_bands):
        """
        Calculate various soil indices from spectral bands
        """
        try:
            indices = {}
            
            # Normalized Difference Vegetation Index (NDVI)
            if 'B08' in soil_bands and 'B04' in soil_bands:
                nir = soil_bands['B08']
                red = soil_bands['B04']
                indices['ndvi'] = (nir - red) / (nir + red + 1e-8)
            
            # Normalized Difference Water Index (NDWI)
            if 'B08' in soil_bands and 'B11' in soil_bands:
                nir = soil_bands['B08']
                swir1 = soil_bands['B11']
                indices['ndwi'] = (nir - swir1) / (nir + swir1 + 1e-8)
            
            # Bare Soil Index (BSI)
            if 'B11' in soil_bands and 'B04' in soil_bands and 'B08' in soil_bands:
                swir1 = soil_bands['B11']
                red = soil_bands['B04']
                nir = soil_bands['B08']
                indices['bsi'] = ((swir1 + red) - (nir + soil_bands.get('B02', red))) / ((swir1 + red) + (nir + soil_bands.get('B02', red)) + 1e-8)
            
            # Soil Adjusted Vegetation Index (SAVI)
            if 'B08' in soil_bands and 'B04' in soil_bands:
                nir = soil_bands['B08']
                red = soil_bands['B04']
                L = 0.5  # Soil brightness correction factor
                indices['savi'] = (1 + L) * (nir - red) / (nir + red + L + 1e-8)
            
            # Enhanced Vegetation Index (EVI)
            if 'B08' in soil_bands and 'B04' in soil_bands and 'B02' in soil_bands:
                nir = soil_bands['B08']
                red = soil_bands['B04']
                blue = soil_bands['B02']
                indices['evi'] = 2.5 * (nir - red) / (nir + 6 * red - 7.5 * blue + 1e-8)
            
            return indices
            
        except Exception as e:
            logger.error(f"Error calculating soil indices: {e}")
            return self._generate_mock_indices()
    
    def _analyze_soil_composition(self, soil_bands):
        """
        Analyze soil composition using spectral characteristics
        """
        try:
            composition = {}
            
            # Estimate organic matter content using NIR and SWIR bands
            if 'B08' in soil_bands and 'B11' in soil_bands:
                nir = soil_bands['B08']
                swir1 = soil_bands['B11']
                
                # Organic matter tends to have higher NIR and lower SWIR reflectance
                organic_matter_index = np.mean(nir) / (np.mean(swir1) + 1e-8)
                composition['organic_matter'] = min(organic_matter_index * 0.3, 1.0)  # Scale to 0-1
            
            # Estimate clay content using SWIR bands
            if 'B11' in soil_bands and 'B12' in soil_bands:
                swir1 = soil_bands['B11']
                swir2 = soil_bands['B12']
                
                # Clay minerals have characteristic absorption features in SWIR
                clay_index = np.mean(swir1) / (np.mean(swir2) + 1e-8)
                composition['clay_content'] = min(clay_index * 0.4, 1.0)
            
            # Estimate sand content
            if 'B04' in soil_bands and 'B11' in soil_bands:
                red = soil_bands['B04']
                swir1 = soil_bands['B11']
                
                # Sandy soils have higher reflectance in visible and SWIR
                sand_index = (np.mean(red) + np.mean(swir1)) / 2
                composition['sand_content'] = min(sand_index * 0.8, 1.0)
            
            # Estimate silt content (remaining fraction)
            total_content = sum(composition.values())
            composition['silt_content'] = max(0, 1.0 - total_content)
            
            # Normalize to ensure sum equals 1
            total = sum(composition.values())
            for key in composition:
                composition[key] = composition[key] / total
            
            return composition
            
        except Exception as e:
            logger.error(f"Error analyzing soil composition: {e}")
            return self._generate_mock_composition()
    
    def _analyze_soil_health(self, soil_indices):
        """
        Analyze soil health indicators from calculated indices
        """
        try:
            health_indicators = {}
            
            # Vegetation health (NDVI-based)
            if 'ndvi' in soil_indices:
                ndvi = np.mean(soil_indices['ndvi'])
                if ndvi > 0.6:
                    health_indicators['vegetation_health'] = 'excellent'
                elif ndvi > 0.4:
                    health_indicators['vegetation_health'] = 'good'
                elif ndvi > 0.2:
                    health_indicators['vegetation_health'] = 'moderate'
                else:
                    health_indicators['vegetation_health'] = 'poor'
            
            # Water stress (NDWI-based)
            if 'ndwi' in soil_indices:
                ndwi = np.mean(soil_indices['ndwi'])
                if ndwi > 0.3:
                    health_indicators['water_stress'] = 'low'
                elif ndwi > 0.1:
                    health_indicators['water_stress'] = 'moderate'
                else:
                    health_indicators['water_stress'] = 'high'
            
            # Soil erosion risk (BSI-based)
            if 'bsi' in soil_indices:
                bsi = np.mean(soil_indices['bsi'])
                if bsi > 0.5:
                    health_indicators['erosion_risk'] = 'high'
                elif bsi > 0.3:
                    health_indicators['erosion_risk'] = 'moderate'
                else:
                    health_indicators['erosion_risk'] = 'low'
            
            # Overall soil health score
            health_score = 0
            if 'vegetation_health' in health_indicators:
                health_scores = {'excellent': 1.0, 'good': 0.8, 'moderate': 0.6, 'poor': 0.3}
                health_score += health_scores[health_indicators['vegetation_health']]
            
            if 'water_stress' in health_indicators:
                stress_scores = {'low': 1.0, 'moderate': 0.7, 'high': 0.4}
                health_score += stress_scores[health_indicators['water_stress']]
            
            if 'erosion_risk' in health_indicators:
                erosion_scores = {'low': 1.0, 'moderate': 0.7, 'high': 0.4}
                health_score += erosion_scores[health_indicators['erosion_risk']]
            
            health_indicators['overall_score'] = health_score / 3
            
            return health_indicators
            
        except Exception as e:
            logger.error(f"Error analyzing soil health: {e}")
            return self._generate_mock_health_indicators()
    
    def _classify_soil_type(self, soil_composition, soil_indices):
        """
        Classify soil type based on composition and indices
        """
        try:
            # USDA soil classification system
            clay = soil_composition.get('clay_content', 0)
            sand = soil_composition.get('sand_content', 0)
            silt = soil_composition.get('silt_content', 0)
            
            # Determine soil texture class
            if clay >= 0.4:
                texture = 'clay'
            elif clay >= 0.27 and clay < 0.4:
                texture = 'clay_loam'
            elif clay >= 0.2 and clay < 0.27:
                texture = 'silty_clay_loam'
            elif clay >= 0.15 and clay < 0.2:
                texture = 'silt_loam'
            elif clay >= 0.1 and clay < 0.15:
                texture = 'loam'
            elif clay >= 0.05 and clay < 0.1:
                texture = 'sandy_loam'
            else:
                texture = 'sand'
            
            # Consider organic matter for classification
            organic_matter = soil_composition.get('organic_matter', 0)
            if organic_matter > 0.2:
                texture = f'organic_{texture}'
            
            return texture
            
        except Exception as e:
            logger.error(f"Error classifying soil type: {e}")
            return 'loam'  # Default classification
    
    def _estimate_soil_moisture(self, soil_bands):
        """
        Estimate soil moisture content from spectral bands
        """
        try:
            if 'B08' in soil_bands and 'B11' in soil_bands:
                nir = soil_bands['B08']
                swir1 = soil_bands['B11']
                
                # Moisture reduces reflectance in SWIR bands
                moisture_index = 1 - (np.mean(swir1) / (np.mean(nir) + 1e-8))
                moisture_content = min(max(moisture_index, 0), 1)
                
                return {
                    'content': moisture_content,
                    'status': 'high' if moisture_content > 0.6 else 'moderate' if moisture_content > 0.3 else 'low'
                }
            
            return {'content': 0.5, 'status': 'moderate'}
            
        except Exception as e:
            logger.error(f"Error estimating soil moisture: {e}")
            return {'content': 0.5, 'status': 'moderate'}
    
    def _generate_soil_recommendations(self, soil_composition, soil_health, soil_moisture):
        """
        Generate soil management recommendations
        """
        recommendations = []
        
        # Organic matter recommendations
        organic_matter = soil_composition.get('organic_matter', 0)
        if organic_matter < 0.1:
            recommendations.append("Add organic matter through compost or manure application")
            recommendations.append("Consider cover cropping to improve soil organic content")
        
        # Clay content recommendations
        clay_content = soil_composition.get('clay_content', 0)
        if clay_content > 0.4:
            recommendations.append("Improve drainage to prevent waterlogging")
            recommendations.append("Add gypsum to improve soil structure")
        elif clay_content < 0.1:
            recommendations.append("Add clay or organic matter to improve water retention")
        
        # Water management recommendations
        moisture_status = soil_moisture.get('status', 'moderate')
        if moisture_status == 'low':
            recommendations.append("Implement irrigation system")
            recommendations.append("Use mulch to retain soil moisture")
        elif moisture_status == 'high':
            recommendations.append("Improve drainage system")
            recommendations.append("Avoid over-irrigation")
        
        # Erosion control recommendations
        erosion_risk = soil_health.get('erosion_risk', 'low')
        if erosion_risk in ['moderate', 'high']:
            recommendations.append("Implement contour farming")
            recommendations.append("Use cover crops to prevent soil erosion")
            recommendations.append("Consider terracing for steep slopes")
        
        return recommendations
    
    def _generate_mock_soil_analysis(self):
        """Generate mock soil analysis for demonstration"""
        return {
            "soil_type": "clay_loam",
            "composition": {
                "clay_content": 0.35,
                "sand_content": 0.25,
                "silt_content": 0.30,
                "organic_matter": 0.10
            },
            "health_indicators": {
                "vegetation_health": "good",
                "water_stress": "moderate",
                "erosion_risk": "low",
                "overall_score": 0.75
            },
            "moisture_content": {
                "content": 0.45,
                "status": "moderate"
            },
            "indices": {
                "ndvi": 0.52,
                "ndwi": 0.18,
                "bsi": 0.28,
                "savi": 0.48,
                "evi": 0.45
            },
            "recommendations": [
                "Add organic matter through compost application",
                "Monitor soil moisture levels",
                "Consider cover cropping in off-season"
            ]
        }
    
    def _generate_mock_bands(self):
        """Generate mock spectral bands"""
        size = self.config.IMAGE_SIZE
        return {
            'B02': np.random.rand(size, size),
            'B03': np.random.rand(size, size),
            'B04': np.random.rand(size, size),
            'B08': np.random.rand(size, size),
            'B11': np.random.rand(size, size),
            'B12': np.random.rand(size, size)
        }
    
    def _generate_mock_indices(self):
        """Generate mock soil indices"""
        return {
            'ndvi': np.random.uniform(0.2, 0.7, (100, 100)),
            'ndwi': np.random.uniform(0.1, 0.4, (100, 100)),
            'bsi': np.random.uniform(0.2, 0.6, (100, 100)),
            'savi': np.random.uniform(0.2, 0.7, (100, 100)),
            'evi': np.random.uniform(0.2, 0.6, (100, 100))
        }
    
    def _generate_mock_composition(self):
        """Generate mock soil composition"""
        return {
            'clay_content': 0.3,
            'sand_content': 0.3,
            'silt_content': 0.3,
            'organic_matter': 0.1
        }
    
    def _generate_mock_health_indicators(self):
        """Generate mock health indicators"""
        return {
            'vegetation_health': 'good',
            'water_stress': 'moderate',
            'erosion_risk': 'low',
            'overall_score': 0.7
        } 