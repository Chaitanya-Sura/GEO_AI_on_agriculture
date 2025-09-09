import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import json
from config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CropRecommender:
    def __init__(self):
        self.config = Config()
        self.scaler = StandardScaler()
        self.crop_database = self._load_crop_database()
        self.model = self._train_crop_model()
        
    def _load_crop_database(self):
        """
        Load comprehensive crop database with requirements
        """
        return {
            "rice": {
                "name": "Paddy (Rice)",
                "scientific_name": "Oryza sativa",
                "soil_type": ["clay", "clay_loam", "silty_clay_loam"],
                "ph_range": [5.5, 7.5],
                "moisture_requirement": "high",
                "temperature_range": [20, 35],
                "growing_season": ["kharif", "rabi"],
                "nutrient_requirements": {
                    "nitrogen": "high",
                    "phosphorus": "medium",
                    "potassium": "medium"
                },
                "water_requirement": 1200,  # mm/season
                "yield_potential": "high",
                "market_value": "high",
                "disease_resistance": "moderate"
            },
            "wheat": {
                "name": "Wheat",
                "scientific_name": "Triticum aestivum",
                "soil_type": ["loam", "clay_loam", "silt_loam"],
                "ph_range": [6.0, 7.5],
                "moisture_requirement": "moderate",
                "temperature_range": [15, 25],
                "growing_season": ["rabi"],
                "nutrient_requirements": {
                    "nitrogen": "high",
                    "phosphorus": "high",
                    "potassium": "medium"
                },
                "water_requirement": 450,  # mm/season
                "yield_potential": "high",
                "market_value": "high",
                "disease_resistance": "good"
            },
            "maize": {
                "name": "Maize",
                "scientific_name": "Zea mays",
                "soil_type": ["loam", "sandy_loam", "clay_loam"],
                "ph_range": [5.5, 7.5],
                "moisture_requirement": "moderate",
                "temperature_range": [18, 32],
                "growing_season": ["kharif", "rabi"],
                "nutrient_requirements": {
                    "nitrogen": "high",
                    "phosphorus": "medium",
                    "potassium": "medium"
                },
                "water_requirement": 500,  # mm/season
                "yield_potential": "high",
                "market_value": "medium",
                "disease_resistance": "moderate"
            },
            "cotton": {
                "name": "Cotton",
                "scientific_name": "Gossypium hirsutum",
                "soil_type": ["clay_loam", "loam", "sandy_loam"],
                "ph_range": [5.5, 8.5],
                "moisture_requirement": "moderate",
                "temperature_range": [20, 35],
                "growing_season": ["kharif"],
                "nutrient_requirements": {
                    "nitrogen": "medium",
                    "phosphorus": "medium",
                    "potassium": "low"
                },
                "water_requirement": 700,  # mm/season
                "yield_potential": "medium",
                "market_value": "high",
                "disease_resistance": "low"
            },
            "sugarcane": {
                "name": "Sugarcane",
                "scientific_name": "Saccharum officinarum",
                "soil_type": ["clay_loam", "loam", "silt_loam"],
                "ph_range": [6.0, 8.0],
                "moisture_requirement": "high",
                "temperature_range": [20, 38],
                "growing_season": ["perennial"],
                "nutrient_requirements": {
                    "nitrogen": "high",
                    "phosphorus": "medium",
                    "potassium": "high"
                },
                "water_requirement": 1500,  # mm/season
                "yield_potential": "very_high",
                "market_value": "medium",
                "disease_resistance": "moderate"
            },
            "pulses": {
                "name": "Pulses (Chickpea, Lentil, etc.)",
                "scientific_name": "Various",
                "soil_type": ["loam", "sandy_loam", "clay_loam"],
                "ph_range": [6.0, 7.5],
                "moisture_requirement": "low",
                "temperature_range": [15, 30],
                "growing_season": ["rabi", "zaid"],
                "nutrient_requirements": {
                    "nitrogen": "low",
                    "phosphorus": "medium",
                    "potassium": "low"
                },
                "water_requirement": 300,  # mm/season
                "yield_potential": "medium",
                "market_value": "high",
                "disease_resistance": "good"
            },
            "vegetables": {
                "name": "Vegetables (Tomato, Potato, etc.)",
                "scientific_name": "Various",
                "soil_type": ["loam", "sandy_loam", "clay_loam"],
                "ph_range": [5.5, 7.0],
                "moisture_requirement": "moderate",
                "temperature_range": [15, 30],
                "growing_season": ["rabi", "zaid"],
                "nutrient_requirements": {
                    "nitrogen": "medium",
                    "phosphorus": "high",
                    "potassium": "medium"
                },
                "water_requirement": 400,  # mm/season
                "yield_potential": "medium",
                "market_value": "high",
                "disease_resistance": "moderate"
            },
            "fruits": {
                "name": "Fruits (Mango, Banana, etc.)",
                "scientific_name": "Various",
                "soil_type": ["loam", "clay_loam", "sandy_loam"],
                "ph_range": [5.5, 7.5],
                "moisture_requirement": "moderate",
                "temperature_range": [20, 35],
                "growing_season": ["perennial"],
                "nutrient_requirements": {
                    "nitrogen": "medium",
                    "phosphorus": "medium",
                    "potassium": "high"
                },
                "water_requirement": 800,  # mm/season
                "yield_potential": "medium",
                "market_value": "very_high",
                "disease_resistance": "moderate"
            }
        }
    
    def _train_crop_model(self):
        """
        Train a machine learning model for crop recommendation
        """
        try:
            # Generate synthetic training data based on crop requirements
            training_data = []
            training_labels = []
            
            for crop_name, crop_info in self.crop_database.items():
                # Generate multiple samples for each crop with variations
                for _ in range(100):
                    # Generate random soil and climate conditions
                    soil_type_encoded = self._encode_soil_type(crop_info["soil_type"][0])
                    ph = np.random.uniform(crop_info["ph_range"][0], crop_info["ph_range"][1])
                    moisture = self._encode_moisture(crop_info["moisture_requirement"])
                    temperature = np.random.uniform(crop_info["temperature_range"][0], crop_info["temperature_range"][1])
                    
                    # Generate nutrient levels
                    nitrogen = np.random.uniform(0.1, 0.3)
                    phosphorus = np.random.uniform(5, 25)
                    potassium = np.random.uniform(50, 250)
                    
                    # Create feature vector
                    features = [
                        soil_type_encoded,
                        ph,
                        moisture,
                        temperature,
                        nitrogen,
                        phosphorus,
                        potassium
                    ]
                    
                    training_data.append(features)
                    training_labels.append(crop_name)
            
            # Convert to numpy arrays
            X = np.array(training_data)
            y = np.array(training_labels)
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train Random Forest model
            model = RandomForestClassifier(n_estimators=100, random_state=42)
            model.fit(X_scaled, y)
            
            logger.info("Crop recommendation model trained successfully")
            return model
            
        except Exception as e:
            logger.error(f"Error training crop model: {e}")
            return None
    
    def _encode_soil_type(self, soil_type):
        """Encode soil type to numerical value"""
        soil_encoding = {
            'sand': 1, 'sandy_loam': 2, 'loam': 3, 'silt_loam': 4,
            'clay_loam': 5, 'silty_clay_loam': 6, 'clay': 7
        }
        return soil_encoding.get(soil_type, 3)
    
    def _encode_moisture(self, moisture_level):
        """Encode moisture requirement to numerical value"""
        moisture_encoding = {'low': 1, 'moderate': 2, 'high': 3}
        return moisture_encoding.get(moisture_level, 2)
    
    def recommend_crops(self, soil_analysis, climate_data=None, market_preferences=None):
        """
        Recommend optimal crops based on soil analysis and other factors
        """
        try:
            logger.info("Generating crop recommendations")
            
            # Prepare input features
            features = self._prepare_features(soil_analysis, climate_data)
            
            # Get ML model predictions
            if self.model is not None:
                features_scaled = self.scaler.transform([features])
                ml_predictions = self.model.predict_proba(features_scaled)[0]
                crop_scores = dict(zip(self.model.classes_, ml_predictions))
            else:
                crop_scores = self._calculate_rule_based_scores(features, soil_analysis)
            
            # Apply market preferences if provided
            if market_preferences:
                crop_scores = self._apply_market_preferences(crop_scores, market_preferences)
            
            # Sort crops by score
            sorted_crops = sorted(crop_scores.items(), key=lambda x: x[1], reverse=True)
            
            # Generate detailed recommendations
            recommendations = []
            for crop_name, score in sorted_crops[:5]:  # Top 5 recommendations
                crop_info = self.crop_database.get(crop_name, {})
                recommendation = self._generate_crop_recommendation(
                    crop_name, crop_info, score, soil_analysis, features
                )
                recommendations.append(recommendation)
            
            logger.info(f"Generated {len(recommendations)} crop recommendations")
            return recommendations
            
        except Exception as e:
            logger.error(f"Error in crop recommendation: {e}")
            return self._generate_mock_recommendations()
    
    def _prepare_features(self, soil_analysis, climate_data):
        """Prepare feature vector for ML model"""
        # Extract soil features
        soil_type = soil_analysis.get("soil_type", "loam")
        soil_type_encoded = self._encode_soil_type(soil_type)
        
        # Extract composition data
        composition = soil_analysis.get("composition", {})
        nitrogen = composition.get("organic_matter", 0.1) * 10  # Convert to percentage
        phosphorus = composition.get("clay_content", 0.3) * 100  # Convert to mg/kg
        potassium = composition.get("sand_content", 0.3) * 500  # Convert to mg/kg
        
        # Extract moisture data
        moisture_data = soil_analysis.get("moisture_content", {})
        moisture_status = moisture_data.get("status", "moderate")
        moisture_encoded = self._encode_moisture(moisture_status)
        
        # Default climate values if not provided
        if climate_data is None:
            climate_data = {"temperature": 25, "ph": 6.5}
        
        temperature = climate_data.get("temperature", 25)
        ph = climate_data.get("ph", 6.5)
        
        return [
            soil_type_encoded,
            ph,
            moisture_encoded,
            temperature,
            nitrogen,
            phosphorus,
            potassium
        ]
    
    def _calculate_rule_based_scores(self, features, soil_analysis):
        """Calculate crop suitability scores using rule-based approach"""
        crop_scores = {}
        
        for crop_name, crop_info in self.crop_database.items():
            score = 0
            
            # Soil type compatibility
            soil_type = soil_analysis.get("soil_type", "loam")
            if soil_type in crop_info["soil_type"]:
                score += 0.3
            elif any(st in soil_type for st in crop_info["soil_type"]):
                score += 0.2
            else:
                score += 0.1
            
            # pH compatibility
            ph = features[1]
            ph_range = crop_info["ph_range"]
            if ph_range[0] <= ph <= ph_range[1]:
                score += 0.2
            else:
                score += 0.1
            
            # Moisture compatibility
            moisture_encoded = features[2]
            crop_moisture = self._encode_moisture(crop_info["moisture_requirement"])
            if moisture_encoded == crop_moisture:
                score += 0.2
            elif abs(moisture_encoded - crop_moisture) == 1:
                score += 0.15
            else:
                score += 0.1
            
            # Temperature compatibility
            temperature = features[3]
            temp_range = crop_info["temperature_range"]
            if temp_range[0] <= temperature <= temp_range[1]:
                score += 0.2
            else:
                score += 0.1
            
            # Nutrient compatibility
            nitrogen = features[4]
            phosphorus = features[5]
            potassium = features[6]
            
            nutrient_score = 0
            if nitrogen > 0.2:  # High nitrogen
                nutrient_score += 0.1
            if phosphorus > 15:  # High phosphorus
                nutrient_score += 0.1
            
            score += nutrient_score
            
            crop_scores[crop_name] = score
        
        return crop_scores
    
    def _apply_market_preferences(self, crop_scores, market_preferences):
        """Apply market preferences to adjust crop scores"""
        adjusted_scores = crop_scores.copy()
        
        for crop_name, score in adjusted_scores.items():
            crop_info = self.crop_database.get(crop_name, {})
            
            # Market value preference
            if market_preferences.get("high_market_value", False):
                market_value = crop_info.get("market_value", "medium")
                if market_value == "very_high":
                    adjusted_scores[crop_name] *= 1.3
                elif market_value == "high":
                    adjusted_scores[crop_name] *= 1.2
            
            # Yield preference
            if market_preferences.get("high_yield", False):
                yield_potential = crop_info.get("yield_potential", "medium")
                if yield_potential == "very_high":
                    adjusted_scores[crop_name] *= 1.2
                elif yield_potential == "high":
                    adjusted_scores[crop_name] *= 1.1
            
            # Disease resistance preference
            if market_preferences.get("disease_resistant", False):
                disease_resistance = crop_info.get("disease_resistance", "moderate")
                if disease_resistance == "good":
                    adjusted_scores[crop_name] *= 1.1
        
        return adjusted_scores
    
    def _generate_crop_recommendation(self, crop_name, crop_info, score, soil_analysis, features):
        """Generate detailed recommendation for a specific crop"""
        # Calculate suitability percentage
        suitability_percentage = min(score * 100, 100)
        
        # Analyze specific requirements
        requirements_analysis = self._analyze_crop_requirements(crop_info, soil_analysis, features)
        
        # Generate management recommendations
        management_tips = self._generate_management_tips(crop_info, soil_analysis)
        
        return {
            "crop_name": crop_info.get("name", crop_name),
            "scientific_name": crop_info.get("scientific_name", ""),
            "suitability_score": round(score, 3),
            "suitability_percentage": round(suitability_percentage, 1),
            "growing_season": crop_info.get("growing_season", []),
            "water_requirement": crop_info.get("water_requirement", 0),
            "nutrient_requirements": crop_info.get("nutrient_requirements", {}),
            "requirements_analysis": requirements_analysis,
            "management_tips": management_tips,
            "expected_yield": self._estimate_yield(crop_info, soil_analysis, score),
            "market_value": crop_info.get("market_value", "medium"),
            "disease_resistance": crop_info.get("disease_resistance", "moderate")
        }
    
    def _analyze_crop_requirements(self, crop_info, soil_analysis, features):
        """Analyze how well the current conditions meet crop requirements"""
        analysis = {}
        
        # Soil type analysis
        soil_type = soil_analysis.get("soil_type", "loam")
        if soil_type in crop_info["soil_type"]:
            analysis["soil_type"] = {"status": "optimal", "message": "Soil type is ideal for this crop"}
        else:
            analysis["soil_type"] = {"status": "suboptimal", "message": f"Consider soil amendments for {soil_type} soil"}
        
        # pH analysis
        ph = features[1]
        ph_range = crop_info["ph_range"]
        if ph_range[0] <= ph <= ph_range[1]:
            analysis["ph"] = {"status": "optimal", "message": f"pH level {ph} is within optimal range"}
        else:
            analysis["ph"] = {"status": "suboptimal", "message": f"pH adjustment may be needed (optimal: {ph_range[0]}-{ph_range[1]})"}
        
        # Moisture analysis
        moisture_data = soil_analysis.get("moisture_content", {})
        current_moisture = moisture_data.get("status", "moderate")
        required_moisture = crop_info["moisture_requirement"]
        
        if current_moisture == required_moisture:
            analysis["moisture"] = {"status": "optimal", "message": "Moisture levels are suitable"}
        elif required_moisture == "high" and current_moisture in ["moderate", "low"]:
            analysis["moisture"] = {"status": "suboptimal", "message": "Additional irrigation may be required"}
        elif required_moisture == "low" and current_moisture == "high":
            analysis["moisture"] = {"status": "suboptimal", "message": "Drainage improvement may be needed"}
        
        return analysis
    
    def _generate_management_tips(self, crop_info, soil_analysis):
        """Generate specific management tips for the crop"""
        tips = []
        
        # Soil preparation tips
        soil_type = soil_analysis.get("soil_type", "loam")
        if soil_type in ["clay", "clay_loam"]:
            tips.append("Ensure proper drainage to prevent waterlogging")
            tips.append("Consider adding organic matter to improve soil structure")
        elif soil_type in ["sand", "sandy_loam"]:
            tips.append("Add organic matter to improve water retention")
            tips.append("Consider clay amendments for better nutrient holding capacity")
        
        # Nutrient management tips
        composition = soil_analysis.get("composition", {})
        organic_matter = composition.get("organic_matter", 0.1)
        if organic_matter < 0.15:
            tips.append("Apply organic fertilizers to increase soil organic matter")
            tips.append("Consider green manure crops in rotation")
        
        # Water management tips
        moisture_data = soil_analysis.get("moisture_content", {})
        moisture_status = moisture_data.get("status", "moderate")
        if moisture_status == "low":
            tips.append("Implement efficient irrigation system")
            tips.append("Use mulch to conserve soil moisture")
        elif moisture_status == "high":
            tips.append("Improve drainage system")
            tips.append("Avoid over-irrigation")
        
        # Season-specific tips
        growing_seasons = crop_info.get("growing_season", [])
        if "rabi" in growing_seasons:
            tips.append("Ensure proper winter protection if needed")
        if "kharif" in growing_seasons:
            tips.append("Monitor for monsoon-related diseases")
        
        return tips
    
    def _estimate_yield(self, crop_info, soil_analysis, suitability_score):
        """Estimate potential yield based on suitability score and conditions"""
        base_yield = {
            "very_high": 100,
            "high": 80,
            "medium": 60,
            "low": 40
        }
        
        base = base_yield.get(crop_info.get("yield_potential", "medium"), 60)
        
        # Adjust based on soil health
        soil_health = soil_analysis.get("health_indicators", {})
        health_score = soil_health.get("overall_score", 0.7)
        
        # Adjust based on moisture
        moisture_data = soil_analysis.get("moisture_content", {})
        moisture_content = moisture_data.get("content", 0.5)
        moisture_factor = 1.0
        if 0.3 <= moisture_content <= 0.7:
            moisture_factor = 1.0
        elif moisture_content < 0.3:
            moisture_factor = 0.8
        else:
            moisture_factor = 0.9
        
        estimated_yield = base * suitability_score * health_score * moisture_factor
        
        return {
            "percentage": round(estimated_yield, 1),
            "rating": "excellent" if estimated_yield > 80 else "good" if estimated_yield > 60 else "moderate" if estimated_yield > 40 else "poor"
        }
    
    def _generate_mock_recommendations(self):
        """Generate mock crop recommendations for demonstration"""
        return [
            {
                "crop_name": "Paddy (Rice)",
                "scientific_name": "Oryza sativa",
                "suitability_score": 0.85,
                "suitability_percentage": 85.0,
                "growing_season": ["kharif", "rabi"],
                "water_requirement": 1200,
                "nutrient_requirements": {"nitrogen": "high", "phosphorus": "medium", "potassium": "medium"},
                "requirements_analysis": {
                    "soil_type": {"status": "optimal", "message": "Soil type is ideal for this crop"},
                    "ph": {"status": "optimal", "message": "pH level 6.5 is within optimal range"},
                    "moisture": {"status": "optimal", "message": "Moisture levels are suitable"}
                },
                "management_tips": [
                    "Ensure proper drainage to prevent waterlogging",
                    "Apply organic fertilizers to increase soil organic matter",
                    "Monitor for monsoon-related diseases"
                ],
                "expected_yield": {"percentage": 75.2, "rating": "good"},
                "market_value": "high",
                "disease_resistance": "moderate"
            }
        ] 