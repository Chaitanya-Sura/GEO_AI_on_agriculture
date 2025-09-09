#!/usr/bin/env python3
"""
GEO AI Setup Script
This script helps set up the GEO AI system and install dependencies.
"""

import subprocess
import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def create_env_file():
    """Create .env file with template values"""
    env_file = Path(".env")
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    print("\n🔧 Creating .env file...")
    env_content = """# Satellite Imagery API Keys
SENTINEL_HUB_CLIENT_ID=your_sentinel_hub_client_id
SENTINEL_HUB_CLIENT_SECRET=your_sentinel_hub_client_secret

# Weather API
OPENWEATHER_API_KEY=your_openweather_api_key

# Soil Data API
SOILGRIDS_API_KEY=your_soilgrids_api_key

# Application Configuration
DEBUG=True
LOG_LEVEL=INFO
MAX_AREA_SIZE=10000
"""
    
    try:
        with open(env_file, 'w') as f:
            f.write(env_content)
        print("✅ .env file created successfully!")
        print("   Please update it with your actual API keys")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def test_imports():
    """Test if all modules can be imported"""
    print("\n🧪 Testing module imports...")
    
    modules_to_test = [
        "numpy",
        "pandas",
        "sklearn",
        "streamlit",
        "folium",
        "plotly",
        "requests"
    ]
    
    failed_imports = []
    for module in modules_to_test:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        return False
    
    print("✅ All required modules imported successfully!")
    return True

def test_custom_modules():
    """Test if custom modules can be imported"""
    print("\n🔧 Testing custom modules...")
    
    custom_modules = [
        "config",
        "satellite_collector",
        "soil_analyzer",
        "crop_recommender",
        "deficiency_analyzer"
    ]
    
    failed_imports = []
    for module in custom_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import custom modules: {', '.join(failed_imports)}")
        return False
    
    print("✅ All custom modules imported successfully!")
    return True

def run_demo():
    """Run the demo script to test functionality"""
    print("\n🚀 Running demo script...")
    try:
        result = subprocess.run([sys.executable, "demo.py"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Demo completed successfully!")
            print("\nDemo output:")
            print(result.stdout)
        else:
            print("❌ Demo failed!")
            print("Error output:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        return False
    
    return True

def main():
    """Main setup function"""
    print("🌱 GEO AI - Agricultural Analysis System Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Setup failed during package installation")
        sys.exit(1)
    
    # Test imports
    if not test_imports():
        print("\n❌ Setup failed during import testing")
        sys.exit(1)
    
    # Test custom modules
    if not test_custom_modules():
        print("\n❌ Setup failed during custom module testing")
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Run demo
    if run_demo():
        print("\n🎉 Setup completed successfully!")
        print("\n📋 Next steps:")
        print("   1. Update .env file with your API keys")
        print("   2. Run the full application: streamlit run app.py")
        print("   3. Or run the demo: python demo.py")
        print("\n📚 For more information, check the README.md file")
    else:
        print("\n❌ Setup completed with warnings")
        print("   Demo failed, but core system is installed")
        print("   Check the error messages above for details")

if __name__ == "__main__":
    main() 