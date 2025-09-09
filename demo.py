#!/usr/bin/env python3
"""
GEO AI Demo Script
This script demonstrates the core functionality of the GEO AI system
without requiring the full Streamlit interface.
"""

import numpy as np
from satellite_collector import SatelliteCollector
from soil_analyzer import SoilAnalyzer
from crop_recommender import CropRecommender
from deficiency_analyzer import DeficiencyAnalyzer
from config import Config

def run_demo():
    """Run a demonstration of the GEO AI system"""
    print("🌱 GEO AI - Agricultural Analysis System Demo")
    print("=" * 50)
    
    # Initialize components
    print("\n1. Initializing system components...")
    satellite_collector = SatelliteCollector()
    soil_analyzer = SoilAnalyzer()
    crop_recommender = CropRecommender()
    deficiency_analyzer = DeficiencyAnalyzer()
    
    # Demo coordinates (India - agricultural area)
    lat, lon = 20.5937, 78.9629
    area_size = 1000  # hectares
    
    print(f"\n2. Collecting satellite imagery for coordinates: {lat}, {lon}")
    print(f"   Area size: {area_size} hectares")
    
    # Collect satellite imagery
    satellite_data = satellite_collector.collect_imagery(lat, lon, area_size)
    print(f"   ✅ Satellite data collected from: {satellite_data['source']}")
    print(f"   📊 Image resolution: {satellite_data['resolution']}m")
    print(f"   🕒 Timestamp: {satellite_data['timestamp']}")
    
    # Analyze soil
    print("\n3. Analyzing soil composition and health...")
    soil_analysis = soil_analyzer.analyze_soil_from_imagery(satellite_data)
    
    print(f"   🌱 Soil type: {soil_analysis['soil_type']}")
    print(f"   📊 Overall health score: {soil_analysis['health_indicators']['overall_score']:.2f}")
    print(f"   💧 Moisture status: {soil_analysis['moisture_content']['status']}")
    
    # Get crop recommendations
    print("\n4. Generating crop recommendations...")
    crop_recommendations = crop_recommender.recommend_crops(soil_analysis)
    
    print(f"   🌾 Top recommendation: {crop_recommendations[0]['crop_name']}")
    print(f"   📈 Suitability score: {crop_recommendations[0]['suitability_score']:.3f}")
    print(f"   💯 Suitability percentage: {crop_recommendations[0]['suitability_percentage']:.1f}%")
    
    # Analyze deficiencies
    print("\n5. Analyzing mineral and water deficiencies...")
    location_data = {"climate": {"annual_precipitation": 1000}}
    deficiency_analysis = deficiency_analyzer.analyze_deficiencies(
        soil_analysis, satellite_data, location_data
    )
    
    risk_level = deficiency_analysis['overall_risk']['level']
    print(f"   ⚠️ Overall risk level: {risk_level}")
    print(f"   🔢 Total deficiencies: {deficiency_analysis['overall_risk']['total_deficiencies']}")
    
    # Display detailed results
    print("\n" + "=" * 50)
    print("📊 DETAILED ANALYSIS RESULTS")
    print("=" * 50)
    
    # Soil composition
    print("\n🌱 SOIL COMPOSITION:")
    composition = soil_analysis['composition']
    for component, percentage in composition.items():
        print(f"   {component.replace('_', ' ').title()}: {percentage:.1%}")
    
    # Top 3 crop recommendations
    print("\n🌾 TOP CROP RECOMMENDATIONS:")
    for i, crop in enumerate(crop_recommendations[:3], 1):
        print(f"   {i}. {crop['crop_name']} - {crop['suitability_percentage']:.1f}% suitable")
        print(f"      Scientific name: {crop['scientific_name']}")
        print(f"      Water requirement: {crop['water_requirement']} mm/season")
        print(f"      Market value: {crop['market_value']}")
        print()
    
    # Deficiency summary
    print("⚠️ DEFICIENCY SUMMARY:")
    mineral_deficiencies = deficiency_analysis['mineral_deficiencies']
    water_deficiencies = deficiency_analysis['water_deficiencies']
    
    if mineral_deficiencies:
        print("   🧪 Mineral deficiencies detected:")
        for mineral, deficiency in mineral_deficiencies.items():
            print(f"      - {mineral.title()}: {deficiency['status']} ({deficiency['impact']} impact)")
    else:
        print("   ✅ No significant mineral deficiencies")
    
    if water_deficiencies:
        print("   💧 Water deficiencies detected:")
        for water_type, deficiency in water_deficiencies.items():
            print(f"      - {water_type.replace('_', ' ').title()}: {deficiency['status']} ({deficiency['impact']} impact)")
    else:
        print("   ✅ No significant water deficiencies")
    
    # Recommendations
    print("\n💡 KEY RECOMMENDATIONS:")
    recommendations = deficiency_analysis['recommendations']
    immediate_actions = recommendations['immediate_actions'][:3]  # Show first 3
    for i, action in enumerate(immediate_actions, 1):
        print(f"   {i}. {action}")
    
    # Cost estimates
    cost_estimates = recommendations['cost_estimates']
    print(f"\n💰 ESTIMATED COSTS:")
    print(f"   Total estimated cost: ${cost_estimates['total_estimated_cost']:,.0f}")
    print(f"   Immediate costs: ${cost_estimates['immediate_costs']:,.0f}")
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed successfully!")
    print("=" * 50)
    print("\nTo run the full interactive application:")
    print("   streamlit run app.py")
    print("\nFor more information, check the README.md file.")

if __name__ == "__main__":
    run_demo() 