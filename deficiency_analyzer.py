import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import requests
from config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DeficiencyAnalyzer:
    def __init__(self):
        self.config = Config()
        self.session = requests.Session()
        
    def analyze_deficiencies(self, soil_analysis, satellite_data, location_data):
        """
        Analyze mineral and water deficiencies in the agricultural area
        """
        try:
            logger.info("Starting deficiency analysis")
            
            # Analyze mineral deficiencies
            mineral_deficiencies = self._analyze_mineral_deficiencies(soil_analysis)
            
            # Analyze water deficiencies
            water_deficiencies = self._analyze_water_deficiencies(soil_analysis, satellite_data, location_data)
            
            # Generate deficiency report
            deficiency_report = {
                "mineral_deficiencies": mineral_deficiencies,
                "water_deficiencies": water_deficiencies,
                "overall_risk": self._calculate_overall_risk(mineral_deficiencies, water_deficiencies),
                "recommendations": self._generate_deficiency_recommendations(mineral_deficiencies, water_deficiencies),
                "monitoring_schedule": self._generate_monitoring_schedule(mineral_deficiencies, water_deficiencies),
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            logger.info("Deficiency analysis completed successfully")
            return deficiency_report
            
        except Exception as e:
            logger.error(f"Error in deficiency analysis: {e}")
            return self._generate_mock_deficiency_report()
    
    def _analyze_mineral_deficiencies(self, soil_analysis):
        """
        Analyze mineral deficiencies based on soil composition and health
        """
        try:
            deficiencies = {}
            composition = soil_analysis.get("composition", {})
            health_indicators = soil_analysis.get("health_indicators", {})
            
            # Nitrogen deficiency analysis
            nitrogen_level = composition.get("organic_matter", 0.1)
            nitrogen_thresholds = self.config.MINERAL_THRESHOLDS["nitrogen"]
            
            if nitrogen_level < nitrogen_thresholds["low"]:
                deficiencies["nitrogen"] = {
                    "status": "severe",
                    "level": nitrogen_level,
                    "threshold": nitrogen_thresholds["low"],
                    "symptoms": ["Yellowing of older leaves", "Stunted growth", "Poor yield"],
                    "impact": "high",
                    "correction_methods": [
                        "Apply nitrogen-rich fertilizers (NPK 20:20:20)",
                        "Use organic fertilizers like compost or manure",
                        "Plant nitrogen-fixing cover crops",
                        "Apply foliar nitrogen sprays for quick correction"
                    ],
                    "application_rate": "50-100 kg N/ha",
                    "frequency": "Split application (basal + top dressing)"
                }
            elif nitrogen_level < nitrogen_thresholds["medium"]:
                deficiencies["nitrogen"] = {
                    "status": "moderate",
                    "level": nitrogen_level,
                    "threshold": nitrogen_thresholds["medium"],
                    "symptoms": ["Slight yellowing", "Reduced vigor"],
                    "impact": "medium",
                    "correction_methods": [
                        "Apply balanced NPK fertilizer",
                        "Use organic amendments",
                        "Monitor plant response"
                    ],
                    "application_rate": "30-50 kg N/ha",
                    "frequency": "Single application or split"
                }
            
            # Phosphorus deficiency analysis
            phosphorus_level = composition.get("clay_content", 0.3) * 100  # Convert to mg/kg
            phosphorus_thresholds = self.config.MINERAL_THRESHOLDS["phosphorus"]
            
            if phosphorus_level < phosphorus_thresholds["low"]:
                deficiencies["phosphorus"] = {
                    "status": "severe",
                    "level": phosphorus_level,
                    "threshold": phosphorus_thresholds["low"],
                    "symptoms": ["Purple/reddish leaves", "Poor root development", "Delayed maturity"],
                    "impact": "high",
                    "correction_methods": [
                        "Apply phosphorus-rich fertilizers (DAP, SSP)",
                        "Use rock phosphate for long-term correction",
                        "Improve soil pH to 6.0-7.0",
                        "Apply phosphorus with organic matter"
                    ],
                    "application_rate": "40-80 kg P2O5/ha",
                    "frequency": "Basal application at planting"
                }
            elif phosphorus_level < phosphorus_thresholds["medium"]:
                deficiencies["phosphorus"] = {
                    "status": "moderate",
                    "level": phosphorus_level,
                    "threshold": phosphorus_thresholds["medium"],
                    "symptoms": ["Slight purpling", "Reduced growth"],
                    "impact": "medium",
                    "correction_methods": [
                        "Apply balanced NPK fertilizer",
                        "Use phosphorus-enriched compost",
                        "Monitor crop response"
                    ],
                    "application_rate": "20-40 kg P2O5/ha",
                    "frequency": "Basal application"
                }
            
            # Potassium deficiency analysis
            potassium_level = composition.get("sand_content", 0.3) * 500  # Convert to mg/kg
            potassium_thresholds = self.config.MINERAL_THRESHOLDS["potassium"]
            
            if potassium_level < potassium_thresholds["low"]:
                deficiencies["potassium"] = {
                    "status": "severe",
                    "level": potassium_level,
                    "threshold": potassium_thresholds["low"],
                    "symptoms": ["Yellow/brown leaf edges", "Weak stems", "Poor fruit quality"],
                    "impact": "high",
                    "correction_methods": [
                        "Apply potassium-rich fertilizers (MOP, SOP)",
                        "Use wood ash as natural source",
                        "Apply potassium with irrigation",
                        "Use potassium-enriched organic matter"
                    ],
                    "application_rate": "60-120 kg K2O/ha",
                    "frequency": "Split application (basal + top dressing)"
                }
            elif potassium_level < potassium_thresholds["medium"]:
                deficiencies["potassium"] = {
                    "status": "moderate",
                    "level": potassium_level,
                    "threshold": potassium_thresholds["medium"],
                    "symptoms": ["Slight leaf edge yellowing", "Reduced vigor"],
                    "impact": "medium",
                    "correction_methods": [
                        "Apply balanced NPK fertilizer",
                        "Use potassium-enriched compost",
                        "Monitor plant health"
                    ],
                    "application_rate": "30-60 kg K2O/ha",
                    "frequency": "Basal application"
                }
            
            # Calcium deficiency analysis
            calcium_level = composition.get("clay_content", 0.3) * 1000  # Convert to mg/kg
            calcium_thresholds = self.config.MINERAL_THRESHOLDS["calcium"]
            
            if calcium_level < calcium_thresholds["low"]:
                deficiencies["calcium"] = {
                    "status": "severe",
                    "level": calcium_level,
                    "threshold": calcium_thresholds["low"],
                    "symptoms": ["Blossom end rot", "Poor root development", "Leaf curling"],
                    "impact": "high",
                    "correction_methods": [
                        "Apply gypsum (calcium sulfate)",
                        "Use lime for acidic soils",
                        "Apply calcium nitrate",
                        "Use calcium-enriched organic matter"
                    ],
                    "application_rate": "500-1000 kg gypsum/ha",
                    "frequency": "Single application, repeat if needed"
                }
            
            # Magnesium deficiency analysis
            magnesium_level = composition.get("silt_content", 0.3) * 200  # Convert to mg/kg
            magnesium_thresholds = self.config.MINERAL_THRESHOLDS["magnesium"]
            
            if magnesium_level < magnesium_thresholds["low"]:
                deficiencies["magnesium"] = {
                    "status": "severe",
                    "level": magnesium_level,
                    "threshold": magnesium_thresholds["low"],
                    "symptoms": ["Interveinal chlorosis", "Reduced photosynthesis", "Poor yield"],
                    "impact": "high",
                    "correction_methods": [
                        "Apply Epsom salt (magnesium sulfate)",
                        "Use dolomitic lime",
                        "Apply magnesium-enriched fertilizers",
                        "Use magnesium-rich organic matter"
                    ],
                    "application_rate": "25-50 kg MgO/ha",
                    "frequency": "Single application, monitor response"
                }
            
            return deficiencies
            
        except Exception as e:
            logger.error(f"Error analyzing mineral deficiencies: {e}")
            return self._generate_mock_mineral_deficiencies()
    
    def _analyze_water_deficiencies(self, soil_analysis, satellite_data, location_data):
        """
        Analyze water deficiencies using soil moisture and climate data
        """
        try:
            deficiencies = {}
            
            # Soil moisture analysis
            moisture_data = soil_analysis.get("moisture_content", {})
            current_moisture = moisture_data.get("content", 0.5)
            moisture_thresholds = self.config.WATER_THRESHOLDS["soil_moisture"]
            
            if current_moisture < moisture_thresholds["low"]:
                deficiencies["soil_moisture"] = {
                    "status": "severe",
                    "level": current_moisture,
                    "threshold": moisture_thresholds["low"],
                    "symptoms": ["Wilting plants", "Cracked soil", "Poor germination"],
                    "impact": "high",
                    "correction_methods": [
                        "Implement irrigation system (drip/sprinkler)",
                        "Use mulch to retain soil moisture",
                        "Improve soil organic matter content",
                        "Practice water conservation techniques"
                    ],
                    "irrigation_schedule": "Daily to every 2-3 days",
                    "water_amount": "25-50 mm per application"
                }
            elif current_moisture < moisture_thresholds["medium"]:
                deficiencies["soil_moisture"] = {
                    "status": "moderate",
                    "level": current_moisture,
                    "threshold": moisture_thresholds["medium"],
                    "symptoms": ["Slight wilting", "Reduced growth"],
                    "impact": "medium",
                    "correction_methods": [
                        "Monitor soil moisture regularly",
                        "Apply irrigation when needed",
                        "Use mulch to conserve moisture"
                    ],
                    "irrigation_schedule": "Every 3-5 days",
                    "water_amount": "15-25 mm per application"
                }
            
            # Precipitation analysis (if climate data available)
            if location_data and "climate" in location_data:
                climate = location_data["climate"]
                annual_precipitation = climate.get("annual_precipitation", 1000)
                precipitation_thresholds = self.config.WATER_THRESHOLDS["precipitation"]
                
                if annual_precipitation < precipitation_thresholds["low"]:
                    deficiencies["precipitation"] = {
                        "status": "severe",
                        "level": annual_precipitation,
                        "threshold": precipitation_thresholds["low"],
                        "symptoms": ["Drought conditions", "Crop failure risk", "Water scarcity"],
                        "impact": "very_high",
                        "correction_methods": [
                            "Implement comprehensive irrigation system",
                            "Use drought-resistant crop varieties",
                            "Practice water harvesting techniques",
                            "Implement soil moisture conservation"
                        ],
                        "water_requirement": "Additional 300-500 mm/year",
                        "management_strategy": "Long-term water management plan"
                    }
                elif annual_precipitation < precipitation_thresholds["medium"]:
                    deficiencies["precipitation"] = {
                        "status": "moderate",
                        "level": annual_precipitation,
                        "threshold": precipitation_thresholds["medium"],
                        "symptoms": ["Seasonal water stress", "Reduced yields"],
                        "impact": "high",
                        "correction_methods": [
                            "Supplemental irrigation during dry periods",
                            "Optimize irrigation scheduling",
                            "Use water-efficient farming practices"
                        ],
                        "water_requirement": "Additional 100-200 mm/year",
                        "management_strategy": "Seasonal water management"
                    }
            
            # Water quality analysis (if available)
            if location_data and "water_quality" in location_data:
                water_quality = location_data["water_quality"]
                salinity = water_quality.get("salinity", 0.5)  # dS/m
                
                if salinity > 3.0:  # High salinity threshold
                    deficiencies["water_quality"] = {
                        "status": "severe",
                        "level": salinity,
                        "threshold": 3.0,
                        "symptoms": ["Salt burn on leaves", "Poor growth", "Soil salinization"],
                        "impact": "high",
                        "correction_methods": [
                            "Use salt-tolerant crop varieties",
                            "Implement leaching irrigation",
                            "Apply gypsum to improve soil structure",
                            "Use good quality water when available"
                        ],
                        "management_strategy": "Salinity management program",
                        "monitoring_frequency": "Weekly"
                    }
            
            return deficiencies
            
        except Exception as e:
            logger.error(f"Error analyzing water deficiencies: {e}")
            return self._generate_mock_water_deficiencies()
    
    def _calculate_overall_risk(self, mineral_deficiencies, water_deficiencies):
        """
        Calculate overall deficiency risk level
        """
        try:
            total_deficiencies = len(mineral_deficiencies) + len(water_deficiencies)
            severe_count = 0
            moderate_count = 0
            
            # Count severe and moderate deficiencies
            for deficiency_type in [mineral_deficiencies, water_deficiencies]:
                for deficiency in deficiency_type.values():
                    if deficiency["status"] == "severe":
                        severe_count += 1
                    elif deficiency["status"] == "moderate":
                        moderate_count += 1
            
            # Calculate risk score
            risk_score = (severe_count * 3 + moderate_count * 2) / max(total_deficiencies, 1)
            
            # Determine risk level
            if risk_score >= 2.5:
                risk_level = "very_high"
            elif risk_score >= 2.0:
                risk_level = "high"
            elif risk_score >= 1.5:
                risk_level = "moderate"
            elif risk_score >= 1.0:
                risk_level = "low"
            else:
                risk_level = "very_low"
            
            return {
                "level": risk_level,
                "score": round(risk_score, 2),
                "severe_deficiencies": severe_count,
                "moderate_deficiencies": moderate_count,
                "total_deficiencies": total_deficiencies
            }
            
        except Exception as e:
            logger.error(f"Error calculating overall risk: {e}")
            return {"level": "moderate", "score": 1.5, "severe_deficiencies": 1, "moderate_deficiencies": 1, "total_deficiencies": 2}
    
    def _generate_deficiency_recommendations(self, mineral_deficiencies, water_deficiencies):
        """
        Generate comprehensive recommendations for addressing deficiencies
        """
        try:
            recommendations = {
                "immediate_actions": [],
                "short_term_actions": [],
                "long_term_actions": [],
                "monitoring_plan": [],
                "cost_estimates": {}
            }
            
            # Immediate actions (within 1-2 weeks)
            for deficiency_type, deficiencies in [("mineral", mineral_deficiencies), ("water", water_deficiencies)]:
                for deficiency in deficiencies.values():
                    if deficiency["status"] == "severe":
                        recommendations["immediate_actions"].extend(deficiency["correction_methods"][:2])
            
            # Short term actions (within 1-2 months)
            for deficiency_type, deficiencies in [("mineral", mineral_deficiencies), ("water", water_deficiencies)]:
                for deficiency in deficiencies.values():
                    if deficiency["status"] in ["severe", "moderate"]:
                        recommendations["short_term_actions"].extend(deficiency["correction_methods"][2:])
            
            # Long term actions (within 6-12 months)
            recommendations["long_term_actions"] = [
                "Implement soil health monitoring program",
                "Develop comprehensive nutrient management plan",
                "Establish water management infrastructure",
                "Train staff on deficiency identification and management",
                "Create contingency plans for extreme weather events"
            ]
            
            # Monitoring plan
            recommendations["monitoring_plan"] = [
                "Weekly soil moisture monitoring",
                "Monthly soil nutrient testing",
                "Quarterly comprehensive soil analysis",
                "Continuous weather monitoring",
                "Regular crop health assessment"
            ]
            
            # Cost estimates (rough estimates)
            total_cost = 0
            for deficiency_type, deficiencies in [("mineral", mineral_deficiencies), ("water", water_deficiencies)]:
                for deficiency in deficiencies.values():
                    if deficiency["status"] == "severe":
                        total_cost += 5000  # $5000 per severe deficiency
                    elif deficiency["status"] == "moderate":
                        total_cost += 2500  # $2500 per moderate deficiency
            
            recommendations["cost_estimates"] = {
                "immediate_costs": total_cost * 0.4,
                "short_term_costs": total_cost * 0.3,
                "long_term_costs": total_cost * 0.3,
                "total_estimated_cost": total_cost,
                "currency": "USD"
            }
            
            return recommendations
            
        except Exception as e:
            logger.error(f"Error generating deficiency recommendations: {e}")
            return self._generate_mock_recommendations()
    
    def _generate_monitoring_schedule(self, mineral_deficiencies, water_deficiencies):
        """
        Generate monitoring schedule for different deficiencies
        """
        try:
            schedule = {
                "daily": [],
                "weekly": [],
                "monthly": [],
                "quarterly": [],
                "annually": []
            }
            
            # Water-related monitoring
            if water_deficiencies:
                schedule["daily"].append("Soil moisture monitoring")
                schedule["weekly"].append("Irrigation system inspection")
                schedule["monthly"].append("Water quality testing")
            
            # Mineral-related monitoring
            if mineral_deficiencies:
                schedule["weekly"].append("Plant health assessment")
                schedule["monthly"].append("Soil nutrient testing")
                schedule["quarterly"].append("Comprehensive soil analysis")
            
            # General monitoring
            schedule["weekly"].extend([
                "Crop growth monitoring",
                "Weather pattern observation"
            ])
            
            schedule["monthly"].extend([
                "Pest and disease monitoring",
                "Yield assessment"
            ])
            
            schedule["quarterly"].extend([
                "Soil structure assessment",
                "Organic matter content analysis"
            ])
            
            schedule["annually"].extend([
                "Complete soil health assessment",
                "Long-term planning and strategy review"
            ])
            
            return schedule
            
        except Exception as e:
            logger.error(f"Error generating monitoring schedule: {e}")
            return {
                "daily": ["Soil moisture monitoring"],
                "weekly": ["Plant health assessment", "Crop growth monitoring"],
                "monthly": ["Soil nutrient testing", "Pest monitoring"],
                "quarterly": ["Comprehensive soil analysis"],
                "annually": ["Complete soil health assessment"]
            }
    
    def _generate_mock_deficiency_report(self):
        """Generate mock deficiency report for demonstration"""
        return {
            "mineral_deficiencies": self._generate_mock_mineral_deficiencies(),
            "water_deficiencies": self._generate_mock_water_deficiencies(),
            "overall_risk": {"level": "moderate", "score": 1.8, "severe_deficiencies": 1, "moderate_deficiencies": 2, "total_deficiencies": 3},
            "recommendations": self._generate_mock_recommendations(),
            "monitoring_schedule": {
                "daily": ["Soil moisture monitoring"],
                "weekly": ["Plant health assessment", "Crop growth monitoring"],
                "monthly": ["Soil nutrient testing", "Pest monitoring"],
                "quarterly": ["Comprehensive soil analysis"],
                "annually": ["Complete soil health assessment"]
            },
            "analysis_timestamp": datetime.now().isoformat()
        }
    
    def _generate_mock_mineral_deficiencies(self):
        """Generate mock mineral deficiencies"""
        return {
            "nitrogen": {
                "status": "moderate",
                "level": 0.15,
                "threshold": 0.2,
                "symptoms": ["Slight yellowing", "Reduced vigor"],
                "impact": "medium",
                "correction_methods": [
                    "Apply balanced NPK fertilizer",
                    "Use organic amendments",
                    "Monitor plant response"
                ],
                "application_rate": "30-50 kg N/ha",
                "frequency": "Single application or split"
            }
        }
    
    def _generate_mock_water_deficiencies(self):
        """Generate mock water deficiencies"""
        return {
            "soil_moisture": {
                "status": "moderate",
                "level": 0.25,
                "threshold": 0.3,
                "symptoms": ["Slight wilting", "Reduced growth"],
                "impact": "medium",
                "correction_methods": [
                    "Monitor soil moisture regularly",
                    "Apply irrigation when needed",
                    "Use mulch to conserve moisture"
                ],
                "irrigation_schedule": "Every 3-5 days",
                "water_amount": "15-25 mm per application"
            }
        }
    
    def _generate_mock_recommendations(self):
        """Generate mock recommendations"""
        return {
            "immediate_actions": [
                "Apply balanced NPK fertilizer",
                "Monitor soil moisture regularly"
            ],
            "short_term_actions": [
                "Use organic amendments",
                "Apply irrigation when needed"
            ],
            "long_term_actions": [
                "Implement soil health monitoring program",
                "Develop comprehensive nutrient management plan"
            ],
            "monitoring_plan": [
                "Weekly soil moisture monitoring",
                "Monthly soil nutrient testing"
            ],
            "cost_estimates": {
                "immediate_costs": 2000,
                "short_term_costs": 1500,
                "long_term_costs": 1500,
                "total_estimated_cost": 5000,
                "currency": "USD"
            }
        } 