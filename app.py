import streamlit as st
import folium
from streamlit_folium import folium_static, st_folium
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

# Import our custom modules
from satellite_collector import SatelliteCollector
from soil_analyzer import SoilAnalyzer
from crop_recommender import CropRecommender
from deficiency_analyzer import DeficiencyAnalyzer
from config import Config

# Page configuration
st.set_page_config(
    page_title="GEO AI - Agricultural Analysis System",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #228B22;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #2E8B57;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .danger-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 0.5rem;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

class GeoAIApp:
    def __init__(self):
        self.config = Config()
        self.satellite_collector = SatelliteCollector()
        self.soil_analyzer = SoilAnalyzer()
        self.crop_recommender = CropRecommender()
        self.deficiency_analyzer = DeficiencyAnalyzer()
        
        # Initialize session state
        if 'analysis_results' not in st.session_state:
            st.session_state.analysis_results = None
        if 'satellite_data' not in st.session_state:
            st.session_state.satellite_data = None
        if 'selected_lat' not in st.session_state:
            st.session_state.selected_lat = self.config.DEFAULT_LAT
        if 'selected_lon' not in st.session_state:
            st.session_state.selected_lon = self.config.DEFAULT_LON
        if 'currency' not in st.session_state:
            st.session_state.currency = 'USD'
    
    def run(self):
        """Main application runner"""
        # Header
        st.markdown('<h1 class="main-header">🌱 GEO AI - Agricultural Analysis System</h1>', unsafe_allow_html=True)
        st.markdown("### Satellite-Based Soil Analysis & Crop Recommendations")
        
        # Sidebar for input parameters
        with st.sidebar:
            st.header("📍 Location & Parameters")
            
            # Map-based location selector
            st.subheader("Pick Location on Map")
            st.caption("Tip: Click anywhere on the map to set the pointer and update coordinates.")
            map_center = [st.session_state.selected_lat, st.session_state.selected_lon]
            sidebar_map = folium.Map(location=map_center, zoom_start=6, control_scale=True)
            folium.Marker(location=map_center, tooltip="Selected Location").add_to(sidebar_map)
            map_output = st_folium(sidebar_map, height=300, width=None, key="sidebar_map")
            if map_output and map_output.get("last_clicked"):
                st.session_state.selected_lat = map_output["last_clicked"]["lat"]
                st.session_state.selected_lon = map_output["last_clicked"]["lng"]
            
            # Location input
            st.subheader("Coordinates")
            col1, col2 = st.columns(2)
            with col1:
                lat = st.number_input("Latitude", value=float(st.session_state.selected_lat), format="%.6f")
            with col2:
                lon = st.number_input("Longitude", value=float(st.session_state.selected_lon), format="%.6f")
            
            # Sync manual edits back to session state
            st.session_state.selected_lat = lat
            st.session_state.selected_lon = lon
            
            # Area size
            area_size = st.slider("Area Size (hectares)", 100, 10000, 1000, 100)
            
            # Analysis date
            analysis_date = st.date_input("Analysis Date", value=datetime.now().date())
            
            # Currency selector
            st.subheader("Currency")
            currency = st.selectbox("Select currency", options=["USD", "INR", "EUR"], index=["USD","INR","EUR"].index(st.session_state.currency))
            st.session_state.currency = currency
            
            # Market preferences
            st.subheader("Market Preferences")
            high_market_value = st.checkbox("Prioritize High Market Value Crops")
            high_yield = st.checkbox("Prioritize High Yield Crops")
            disease_resistant = st.checkbox("Prioritize Disease Resistant Crops")
            
            market_preferences = {
                "high_market_value": high_market_value,
                "high_yield": high_yield,
                "disease_resistant": disease_resistant
            }
            
            # Analysis button
            if st.button("🚀 Start Analysis", type="primary", use_container_width=True):
                with st.spinner("Collecting satellite data and analyzing..."):
                    self._run_analysis(lat, lon, area_size, analysis_date, market_preferences)
        
        # Main content area
        if st.session_state.analysis_results:
            self._display_results()
        else:
            self._display_welcome()
    
    def _run_analysis(self, lat, lon, area_size, analysis_date, market_preferences):
        """Run the complete analysis pipeline"""
        try:
            # Step 1: Collect satellite imagery
            st.info("🛰️ Collecting satellite imagery...")
            satellite_data = self.satellite_collector.collect_imagery(lat, lon, area_size, analysis_date)
            st.session_state.satellite_data = satellite_data
            
            # Step 2: Analyze soil
            st.info("🔬 Analyzing soil composition...")
            soil_analysis = self.soil_analyzer.analyze_soil_from_imagery(satellite_data)
            
            # Step 3: Get crop recommendations
            st.info("🌾 Generating crop recommendations...")
            climate_data = {"temperature": 25, "ph": 6.5}  # Mock climate data
            crop_recommendations = self.crop_recommender.recommend_crops(
                soil_analysis, climate_data, market_preferences
            )
            
            # Step 4: Analyze deficiencies
            st.info("⚠️ Analyzing mineral and water deficiencies...")
            location_data = {"climate": {"annual_precipitation": 1000}}
            deficiency_analysis = self.deficiency_analyzer.analyze_deficiencies(
                soil_analysis, satellite_data, location_data
            )
            
            # Store results
            st.session_state.analysis_results = {
                "soil_analysis": soil_analysis,
                "crop_recommendations": crop_recommendations,
                "deficiency_analysis": deficiency_analysis,
                "location": {"lat": lat, "lon": lon, "area_size": area_size},
                "timestamp": datetime.now().isoformat(),
                "currency": st.session_state.currency
            }
            
            st.success("✅ Analysis completed successfully!")
            
        except Exception as e:
            st.error(f"❌ Error during analysis: {str(e)}")
    
    def _display_welcome(self):
        """Display welcome message and instructions"""
        st.markdown("""
        ## 🎯 Welcome to GEO AI Agricultural Analysis System
        
        This advanced system uses satellite imagery and artificial intelligence to:
        
        - **🛰️ Collect high-resolution satellite data** from Sentinel-2 and Landsat satellites
        - **🔬 Analyze soil composition** and health indicators using spectral analysis
        - **🌾 Recommend optimal crops** based on soil conditions and market preferences
        - **⚠️ Detect mineral and water deficiencies** with detailed correction methods
        - **📊 Provide comprehensive reports** with actionable recommendations
        
        ### 🚀 Getting Started
        
        1. **Set Coordinates**: Enter the latitude and longitude of your agricultural area
        2. **Configure Parameters**: Adjust area size and analysis preferences
        3. **Start Analysis**: Click the analysis button to begin the process
        4. **Review Results**: Get detailed insights and recommendations
        
        ### 📍 Example Locations
        
        - **India (Agricultural)**: Lat: 20.5937, Lon: 78.9629
        - **USA (Corn Belt)**: Lat: 41.8781, Lon: -87.6298
        - **Brazil (Soybean)**: Lat: -15.7801, Lon: -47.9292
        
        ---
        
        *Ready to analyze your agricultural land? Use the sidebar to configure parameters and start your analysis!*
        """)
        
        # Display sample map
        st.subheader("🗺️ Sample Agricultural Areas")
        sample_map = folium.Map(location=[20.5937, 78.9629], zoom_start=5)
        
        # Add sample agricultural areas
        sample_locations = [
            {"name": "India - Rice Belt", "lat": 20.5937, "lon": 78.9629, "crop": "Rice"},
            {"name": "USA - Corn Belt", "lat": 41.8781, "lon": -87.6298, "crop": "Corn"},
            {"name": "Brazil - Soybean", "lat": -15.7801, "lon": -47.9292, "crop": "Soybean"},
            {"name": "China - Wheat", "lat": 35.8617, "lon": 104.1954, "crop": "Wheat"}
        ]
        
        for loc in sample_locations:
            folium.Marker(
                [loc["lat"], loc["lon"]],
                popup=f"<b>{loc['name']}</b><br>Primary Crop: {loc['crop']}",
                icon=folium.Icon(color='green', icon='leaf')
            ).add_to(sample_map)
        
        folium_static(sample_map, width=800, height=400)
    
    def _display_results(self):
        """Display analysis results"""
        results = st.session_state.analysis_results
        
        # Results header
        st.markdown("## 📊 Analysis Results")
        
        # Location info
        location = results["location"]
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Latitude", f"{location['lat']:.4f}")
        with col2:
            st.metric("Longitude", f"{location['lon']:.4f}")
        with col3:
            st.metric("Area Size", f"{location['area_size']:,} hectares")
        
        # Tabs for different analysis sections
        tab1, tab2, tab3, tab4 = st.tabs(["🗺️ Map View", "🔬 Soil Analysis", "🌾 Crop Recommendations", "⚠️ Deficiency Analysis"])
        
        with tab1:
            self._display_map_view(results)
        
        with tab2:
            self._display_soil_analysis(results["soil_analysis"])
        
        with tab3:
            self._display_crop_recommendations(results["crop_recommendations"])
        
        with tab4:
            self._display_deficiency_analysis(results["deficiency_analysis"]) 
    
    def _display_map_view(self, results):
        """Display interactive map with analysis results"""
        st.subheader("🗺️ Location & Analysis Overview")
        
        # Create map centered on analysis location
        location = results["location"]
        m = folium.Map(location=[location["lat"], location["lon"]], zoom_start=12)
        
        # Add analysis location marker
        folium.Marker(
            [location["lat"], location["lon"]],
            popup=f"<b>Analysis Location</b><br>Area: {location['area_size']:,} hectares<br>Date: {results['timestamp'][:10]}",
            icon=folium.Icon(color='red', icon='info-sign')
        ).add_to(m)
        
        # Add area boundary (approximate)
        area_km = (location["area_size"] ** 0.5) / 10  # Approximate conversion
        folium.Circle(
            [location["lat"], location["lon"]],
            radius=area_km * 1000,  # Convert to meters
            color='green',
            fill=True,
            fillOpacity=0.2,
            popup=f"Analysis Area: {location['area_size']:,} hectares"
        ).add_to(m)
        
        # Display map
        folium_static(m, width=800, height=500)
        
        # Satellite data info
        if st.session_state.satellite_data:
            satellite_data = st.session_state.satellite_data
            st.subheader("🛰️ Satellite Data Information")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Data Source", satellite_data["source"])
            with col2:
                st.metric("Resolution", f"{satellite_data['resolution']}m")
            with col3:
                st.metric("Image Size", f"{satellite_data['data'].shape[0]}x{satellite_data['data'].shape[1]}")
            
            # Display metadata
            if "metadata" in satellite_data:
                metadata = satellite_data["metadata"]
                st.write("**Metadata:**")
                for key, value in metadata.items():
                    if isinstance(value, (int, float)):
                        st.write(f"- {key.replace('_', ' ').title()}: {value:.3f}")
                    else:
                        st.write(f"- {key.replace('_', ' ').title()}: {value}")
    
    def _display_soil_analysis(self, soil_analysis):
        """Display soil analysis results"""
        st.subheader("🔬 Soil Analysis Results")
        
        # Soil type and composition
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 🌱 Soil Classification")
            soil_type = soil_analysis["soil_type"].replace("_", " ").title()
            st.markdown(f"**Soil Type:** {soil_type}")
            
            # Soil composition pie chart
            composition = soil_analysis["composition"]
            composition_df = pd.DataFrame([
                {"Component": k.replace("_", " ").title(), "Percentage": v * 100}
                for k, v in composition.items()
            ])
            
            fig = px.pie(composition_df, values="Percentage", names="Component", 
                        title="Soil Composition")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 📊 Soil Health Indicators")
            
            health_indicators = soil_analysis["health_indicators"]
            
            # Overall health score
            overall_score = health_indicators.get("overall_score", 0)
            st.metric("Overall Health Score", f"{overall_score:.2f}")
            
            # Individual indicators
            for indicator, value in health_indicators.items():
                if indicator != "overall_score":
                    indicator_name = indicator.replace("_", " ").title()
                    if isinstance(value, str):
                        st.write(f"**{indicator_name}:** {value.title()}")
                    else:
                        st.write(f"**{indicator_name}:** {value:.2f}")
            
            # Moisture content
            moisture_data = soil_analysis["moisture_content"]
            st.markdown("### 💧 Soil Moisture")
            st.metric("Moisture Content", f"{moisture_data['content']:.1%}")
            st.write(f"**Status:** {moisture_data['status'].title()}")
        
        # Soil indices visualization
        st.markdown("### 📈 Soil Indices")
        indices = soil_analysis["indices"]
        
        if indices:
            indices_data = []
            for index_name, index_value in indices.items():
                if isinstance(index_value, np.ndarray):
                    mean_value = np.mean(index_value)
                else:
                    mean_value = index_value
                indices_data.append({"Index": index_name.upper(), "Value": mean_value})
            
            indices_df = pd.DataFrame(indices_data)
            fig = px.bar(indices_df, x="Index", y="Value", title="Soil Indices Values")
            st.plotly_chart(fig, use_container_width=True)
        
        # Recommendations
        st.markdown("### 💡 Soil Management Recommendations")
        recommendations = soil_analysis["recommendations"]
        for i, rec in enumerate(recommendations, 1):
            st.write(f"{i}. {rec}")
    
    def _display_crop_recommendations(self, crop_recommendations):
        """Display crop recommendations"""
        st.subheader("🌾 Crop Recommendations")
        
        if not crop_recommendations:
            st.warning("No crop recommendations available.")
            return
        
        # Top recommendation
        top_crop = crop_recommendations[0]
        st.markdown("### 🥇 Top Recommendation")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.markdown(f"**Crop:** {top_crop['crop_name']}")
            st.markdown(f"**Scientific Name:** {top_crop['scientific_name']}")
            st.markdown(f"**Suitability Score:** {top_crop['suitability_score']:.3f}")
            st.markdown(f"**Suitability:** {top_crop['suitability_percentage']:.1f}%")
        
        with col2:
            # Suitability gauge chart
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=top_crop['suitability_percentage'],
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Suitability %"},
                delta={'reference': 50},
                gauge={
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkgreen"},
                    'steps': [
                        {'range': [0, 50], 'color': "lightgray"},
                        {'range': [50, 75], 'color': "yellow"},
                        {'range': [75, 100], 'color': "green"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 90
                    }
                }
            ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        # Crop details
        st.markdown("### 📋 Crop Details")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Growing Season:** {', '.join(top_crop['growing_season'])}")
            st.write(f"**Water Requirement:** {top_crop['water_requirement']} mm/season")
            st.write(f"**Market Value:** {top_crop['market_value'].title()}")
            st.write(f"**Disease Resistance:** {top_crop['disease_resistance'].title()}")
        
        with col2:
            st.write(f"**Expected Yield:** {top_crop['expected_yield']['rating'].title()}")
            st.write(f"**Yield Score:** {top_crop['expected_yield']['percentage']:.1f}%")
            
            # Nutrient requirements
            st.markdown("**Nutrient Requirements:**")
            for nutrient, level in top_crop['nutrient_requirements'].items():
                st.write(f"- {nutrient.title()}: {level.title()}")
        
        # Requirements analysis
        st.markdown("### 🔍 Requirements Analysis")
        requirements = top_crop['requirements_analysis']
        
        for requirement, analysis in requirements.items():
            requirement_name = requirement.replace("_", " ").title()
            status = analysis['status']
            message = analysis['message']
            
            if status == "optimal":
                st.markdown(f"✅ **{requirement_name}:** {message}")
            else:
                st.markdown(f"⚠️ **{requirement_name}:** {message}")
        
        # Management tips
        st.markdown("### 💡 Management Tips")
        for i, tip in enumerate(top_crop['management_tips'], 1):
            st.write(f"{i}. {tip}")
        
        # All recommendations comparison
        st.markdown("### 📊 All Recommendations Comparison")
        
        comparison_data = []
        for crop in crop_recommendations:
            comparison_data.append({
                "Crop": crop['crop_name'],
                "Suitability Score": crop['suitability_score'],
                "Suitability %": crop['suitability_percentage'],
                "Water Requirement": crop['water_requirement'],
                "Market Value": crop['market_value'],
                "Expected Yield": crop['expected_yield']['rating']
            })
        
        comparison_df = pd.DataFrame(comparison_data)
        st.dataframe(comparison_df, use_container_width=True)
        
        # Suitability comparison chart
        fig = px.bar(comparison_df, x="Crop", y="Suitability %", 
                    title="Crop Suitability Comparison",
                    color="Suitability %", color_continuous_scale="Greens")
        st.plotly_chart(fig, use_container_width=True)
    
    def _display_deficiency_analysis(self, deficiency_analysis):
        """Display deficiency analysis results"""
        st.subheader("⚠️ Deficiency Analysis")
        
        # Overall risk assessment
        overall_risk = deficiency_analysis["overall_risk"]
        risk_level = overall_risk["level"]
        
        st.markdown("### 🚨 Overall Risk Assessment")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Risk Level", risk_level.replace("_", " ").title())
        with col2:
            st.metric("Risk Score", f"{overall_risk['score']:.2f}")
        with col3:
            st.metric("Severe Deficiencies", overall_risk['severe_deficiencies'])
        with col4:
            st.metric("Total Deficiencies", overall_risk['total_deficiencies'])
        
        # Risk level indicator
        if risk_level == "very_high":
            st.markdown('<div class="danger-box">🚨 Very High Risk: Immediate action required!</div>', unsafe_allow_html=True)
        elif risk_level == "high":
            st.markdown('<div class="warning-box">⚠️ High Risk: Prompt attention needed</div>', unsafe_allow_html=True)
        elif risk_level == "moderate":
            st.markdown('<div class="warning-box">⚠️ Moderate Risk: Monitor and plan improvements</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="success-box">✅ Low Risk: Good soil health maintained</div>', unsafe_allow_html=True)
        
        # Currency conversion
        currency = st.session_state.get('currency', 'USD')
        symbols = {"USD": "$", "INR": "₹", "EUR": "€"}
        rates = {"USD": 1.0, "INR": 83.0, "EUR": 0.92}
        symbol = symbols.get(currency, "$")
        rate = rates.get(currency, 1.0)
        
        # Mineral deficiencies
        mineral_deficiencies = deficiency_analysis["mineral_deficiencies"]
        if mineral_deficiencies:
            st.markdown("### 🧪 Mineral Deficiencies")
            
            for mineral, deficiency in mineral_deficiencies.items():
                mineral_name = mineral.title()
                status = deficiency["status"]
                impact = deficiency["impact"]
                
                if status == "severe":
                    st.markdown(f'<div class="danger-box">', unsafe_allow_html=True)
                elif status == "moderate":
                    st.markdown(f'<div class="warning-box">', unsafe_allow_html=True)
                
                st.markdown(f"**{mineral_name} Deficiency ({status.title()})**")
                if isinstance(deficiency.get('level'), (int, float)):
                    st.write(f"**Level:** {deficiency['level']}")
                if isinstance(deficiency.get('threshold'), (int, float)):
                    st.write(f"**Threshold:** {deficiency['threshold']}")
                st.write(f"**Impact:** {impact.title()}")
                
                st.markdown("**Symptoms:**")
                for symptom in deficiency["symptoms"]:
                    st.write(f"- {symptom}")
                
                st.markdown("**Correction Methods:**")
                for method in deficiency["correction_methods"]:
                    st.write(f"- {method}")
                
                if "application_rate" in deficiency:
                    st.write(f"**Application Rate:** {deficiency['application_rate']}")
                if "frequency" in deficiency:
                    st.write(f"**Frequency:** {deficiency['frequency']}")
                
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.success("✅ No significant mineral deficiencies detected!")
        
        # Water deficiencies
        water_deficiencies = deficiency_analysis["water_deficiencies"]
        if water_deficiencies:
            st.markdown("### 💧 Water Deficiencies")
            
            for water_type, deficiency in water_deficiencies.items():
                water_name = water_type.replace("_", " ").title()
                status = deficiency["status"]
                impact = deficiency["impact"]
                
                if status == "severe":
                    st.markdown(f'<div class="danger-box">', unsafe_allow_html=True)
                elif status == "moderate":
                    st.markdown(f'<div class="warning-box">', unsafe_allow_html=True)
                
                st.markdown(f"**{water_name} Deficiency ({status.title()})**")
                if isinstance(deficiency.get('level'), (int, float)):
                    st.write(f"**Level:** {deficiency['level']}")
                if isinstance(deficiency.get('threshold'), (int, float)):
                    st.write(f"**Threshold:** {deficiency['threshold']}")
                st.write(f"**Impact:** {impact.title()}")
                
                st.markdown("**Symptoms:**")
                for symptom in deficiency["symptoms"]:
                    st.write(f"- {symptom}")
                
                st.markdown("**Correction Methods:**")
                for method in deficiency["correction_methods"]:
                    st.write(f"- {method}")
                
                if "irrigation_schedule" in deficiency:
                    st.write(f"**Irrigation Schedule:** {deficiency['irrigation_schedule']}")
                if "water_amount" in deficiency:
                    st.write(f"**Water Amount:** {deficiency['water_amount']}")
                
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.success("✅ No significant water deficiencies detected!")
        
        # Recommendations
        recommendations = deficiency_analysis["recommendations"]
        st.markdown("### 💡 Deficiency Management Recommendations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**🚀 Immediate Actions (1-2 weeks)**")
            for action in recommendations["immediate_actions"]:
                st.write(f"• {action}")
        
        with col2:
            st.markdown("**📅 Short-term Actions (1-2 months)**")
            for action in recommendations["short_term_actions"]:
                st.write(f"• {action}")
        
        st.markdown("**🔮 Long-term Actions (6-12 months)**")
        for action in recommendations["long_term_actions"]:
            st.write(f"• {action}")
        
        # Cost estimates with currency conversion
        cost_estimates = recommendations["cost_estimates"].copy()
        converted = {k: (v * rate if isinstance(v, (int, float)) else v) for k, v in cost_estimates.items()}
        converted["currency"] = currency
        
        st.markdown("### 💰 Estimated Costs")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Immediate Costs", f"{symbol}{converted['immediate_costs']:,.0f}")
        with col2:
            st.metric("Short-term Costs", f"{symbol}{converted['short_term_costs']:,.0f}")
        with col3:
            st.metric("Long-term Costs", f"{symbol}{converted['long_term_costs']:,.0f}")
        with col4:
            st.metric("Total Estimated Cost", f"{symbol}{converted['total_estimated_cost']:,.0f}")
        
        # Monitoring schedule
        monitoring_schedule = deficiency_analysis["monitoring_schedule"]
        st.markdown("### 📊 Monitoring Schedule")
        
        schedule_cols = st.columns(len(monitoring_schedule))
        for i, (frequency, tasks) in enumerate(monitoring_schedule.items()):
            with schedule_cols[i]:
                st.markdown(f"**{frequency.title()}**")
                for task in tasks:
                    st.write(f"• {task}")

def main():
    """Main application entry point"""
    app = GeoAIApp()
    app.run()

if __name__ == "__main__":
    main() 