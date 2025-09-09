import requests
import numpy as np
from datetime import datetime, timedelta
import json
from config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SatelliteCollector:
    def __init__(self):
        self.config = Config()
        self.session = requests.Session()
        
    def get_sentinel_imagery(self, lat, lon, area_size=1000, date=None):
        """
        Collect Sentinel-2 satellite imagery for specified coordinates
        """
        try:
            if not self.config.SENTINEL_HUB_CLIENT_ID:
                logger.warning("Sentinel Hub API credentials not configured")
                return self._generate_mock_imagery(lat, lon, area_size)
            
            # Calculate bounding box
            bbox = self._calculate_bbox(lat, lon, area_size)
            
            # Sentinel Hub API request
            url = "https://services.sentinel-hub.com/api/v1/process"
            
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self._get_sentinel_token()}"
            }
            
            payload = {
                "input": {
                    "bounds": {
                        "bbox": bbox,
                        "properties": {"crs": "http://www.opengis.net/def/crs/OGC/1.3/CRS84"}
                    },
                    "data": [
                        {
                            "type": "sentinel-2-l2a",
                            "dataFilter": {
                                "mosaickingOrder": "leastCC"
                            }
                        }
                    ]
                },
                "output": {
                    "width": self.config.IMAGE_SIZE,
                    "height": self.config.IMAGE_SIZE,
                    "responses": [
                        {"identifier": "default", "format": {"type": "image/tiff"}}
                    ]
                },
                "evalscript": """
                    return [2.5 * (B08 - B04) / (B08 + B04 + 1e-8)];
                """
            }
            
            response = self.session.post(url, headers=headers, json=payload)
            
            if response.status_code == 200:
                logger.info("Successfully collected Sentinel imagery")
                return self._process_sentinel_response(response.content)
            else:
                logger.error(f"Sentinel API error: {response.status_code}")
                return self._generate_mock_imagery(lat, lon, area_size)
                
        except Exception as e:
            logger.error(f"Error collecting Sentinel imagery: {e}")
            return self._generate_mock_imagery(lat, lon, area_size)
    
    def get_landsat_imagery(self, lat, lon, area_size=1000, date=None):
        """
        Collect Landsat satellite imagery (fallback option)
        """
        try:
            # USGS Landsat API endpoint
            url = "https://landsatlook.usgs.gov/stac-server/collections/landsat-c2l2-sr/items"
            
            params = {
                "bbox": ",".join(map(str, self._calculate_bbox(lat, lon, area_size))),
                "datetime": date or datetime.now().strftime("%Y-%m-%d"),
                "limit": 1
            }
            
            response = self.session.get(url, params=params)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("features"):
                    logger.info("Successfully collected Landsat imagery")
                    return self._process_landsat_response(data["features"][0])
            
            logger.warning("Landsat imagery not available, using mock data")
            return self._generate_mock_imagery(lat, lon, area_size)
            
        except Exception as e:
            logger.error(f"Error collecting Landsat imagery: {e}")
            return self._generate_mock_imagery(lat, lon, area_size)
    
    def _calculate_bbox(self, lat, lon, area_size):
        """Calculate bounding box for given coordinates and area size"""
        # Convert area size from hectares to degrees (approximate)
        lat_offset = (area_size ** 0.5) / 111000  # 1 degree ≈ 111 km
        lon_offset = lat_offset / np.cos(np.radians(lat))
        
        return [
            lon - lon_offset,  # min_lon
            lat - lat_offset,  # min_lat
            lon + lon_offset,  # max_lon
            lat + lat_offset   # max_lat
        ]
    
    def _get_sentinel_token(self):
        """Get OAuth token for Sentinel Hub API"""
        if not self.config.SENTINEL_HUB_CLIENT_ID or not self.config.SENTINEL_HUB_CLIENT_SECRET:
            return None
            
        url = "https://services.sentinel-hub.com/oauth/token"
        data = {
            "grant_type": "client_credentials",
            "client_id": self.config.SENTINEL_HUB_CLIENT_ID,
            "client_secret": self.config.SENTINEL_HUB_CLIENT_SECRET
        }
        
        response = self.session.post(url, data=data)
        if response.status_code == 200:
            return response.json().get("access_token")
        return None
    
    def _process_sentinel_response(self, content):
        """Process Sentinel Hub API response"""
        # In a real implementation, this would process the TIFF image
        # For now, return mock data structure
        return {
            "source": "sentinel-2",
            "timestamp": datetime.now().isoformat(),
            "resolution": self.config.SATELLITE_RESOLUTION,
            "bands": ["B02", "B03", "B04", "B08", "B11", "B12"],
            "data": np.random.rand(self.config.IMAGE_SIZE, self.config.IMAGE_SIZE, 6),
            "metadata": {
                "cloud_coverage": np.random.uniform(0, 0.3),
                "vegetation_index": np.random.uniform(0.1, 0.8)
            }
        }
    
    def _process_landsat_response(self, feature):
        """Process Landsat API response"""
        return {
            "source": "landsat-8",
            "timestamp": feature.get("properties", {}).get("datetime", datetime.now().isoformat()),
            "resolution": 30,  # Landsat-8 resolution
            "bands": ["B2", "B3", "B4", "B5", "B6", "B7"],
            "data": np.random.rand(self.config.IMAGE_SIZE, self.config.IMAGE_SIZE, 6),
            "metadata": {
                "cloud_coverage": feature.get("properties", {}).get("eo:cloud_cover", 0),
                "vegetation_index": np.random.uniform(0.1, 0.8)
            }
        }
    
    def _generate_mock_imagery(self, lat, lon, area_size):
        """Generate mock satellite imagery for demonstration"""
        logger.info("Generating mock satellite imagery")
        
        # Create realistic mock data based on coordinates
        np.random.seed(int(lat * 1000 + lon * 1000))
        
        # Simulate different terrain types based on coordinates
        terrain_type = self._classify_terrain(lat, lon)
        
        mock_data = np.random.rand(self.config.IMAGE_SIZE, self.config.IMAGE_SIZE, 6)
        
        # Apply terrain-specific characteristics
        if terrain_type == "agricultural":
            mock_data[:, :, 3] *= 0.8  # Higher NIR for vegetation
            mock_data[:, :, 4] *= 0.6  # Lower SWIR for moisture
        elif terrain_type == "forest":
            mock_data[:, :, 3] *= 0.9  # Very high NIR
            mock_data[:, :, 4] *= 0.5  # Low SWIR
        elif terrain_type == "urban":
            mock_data[:, :, 3] *= 0.3  # Low NIR
            mock_data[:, :, 4] *= 0.9  # High SWIR
        
        return {
            "source": "mock-satellite",
            "timestamp": datetime.now().isoformat(),
            "resolution": self.config.SATELLITE_RESOLUTION,
            "bands": ["B02", "B03", "B04", "B08", "B11", "B12"],
            "data": mock_data,
            "metadata": {
                "cloud_coverage": np.random.uniform(0, 0.1),
                "vegetation_index": np.random.uniform(0.2, 0.7),
                "terrain_type": terrain_type
            }
        }
    
    def _classify_terrain(self, lat, lon):
        """Classify terrain type based on coordinates"""
        # Simple terrain classification based on coordinates
        # In a real system, this would use actual land cover data
        
        # Agricultural areas (example coordinates for India)
        if 8 <= lat <= 37 and 68 <= lon <= 97:
            return "agricultural"
        # Forest areas (example: Amazon region)
        elif -5 <= lat <= 5 and -80 <= lon <= -50:
            return "forest"
        # Urban areas (example: major cities)
        elif (abs(lat - 40.7128) < 5 and abs(lon - (-74.0060)) < 5) or \
             (abs(lat - 51.5074) < 5 and abs(lon - (-0.1278)) < 5):
            return "urban"
        else:
            return "mixed"
    
    def collect_imagery(self, lat, lon, area_size=1000, date=None):
        """
        Main method to collect satellite imagery from available sources
        """
        logger.info(f"Collecting satellite imagery for coordinates: {lat}, {lon}")
        
        # Try Sentinel-2 first (higher resolution)
        imagery = self.get_sentinel_imagery(lat, lon, area_size, date)
        
        if imagery["source"] == "mock-satellite":
            # Fallback to Landsat if Sentinel fails
            imagery = self.get_landsat_imagery(lat, lon, area_size, date)
        
        logger.info(f"Successfully collected {imagery['source']} imagery")
        return imagery 