"""Fetch data from NASA POWER API."""

import requests
from datetime import datetime, timedelta
import numpy as np
from config import POWER_API_BASE, POWER_PARAMS, POWER_COMMUNITY


def fetch_nasa_power(lat: float, lon: float, days: int = 30) -> dict:
    """Fetch weather data from NASA POWER API."""
    try:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)
        
        url = f"{POWER_API_BASE}?parameters={POWER_PARAMS}&community={POWER_COMMUNITY}&longitude={lon}&latitude={lat}&start={start_date.strftime('%Y%m%d')}&end={end_date.strftime('%Y%m%d')}&format=JSON"
        
        print(f"Fetching: {url}")
        
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        
        if "properties" in data and "parameter" in data["properties"]:
            params_data = data["properties"]["parameter"]
            print(f"API Success: {list(params_data.keys())}")
            return {
                "source": "NASA POWER API",
                "data": params_data,
                "success": True,
            }
        else:
            print(f"Unexpected API response structure: {data.keys()}")
            raise ValueError("Invalid API response structure")
            
    except Exception as e:
        print(f"API fetch failed: {e}")
        return generate_location_mock_data(lat, lon)


def generate_location_mock_data(lat: float, lon: float) -> dict:
    """Generate mock data based on actual location characteristics."""
    # Solar irradiance: Higher near equator, decreases toward poles
    base_solar = 6.0 - abs(lat) * 0.04
    solar_variation = np.random.uniform(-0.3, 0.3)
    solar_irradiance = max(2.5, min(7.5, base_solar + solar_variation))
    
    # Wind speed: Higher at coastal areas and higher latitudes
    base_wind = 3.0 + abs(lat) * 0.03
    wind_variation = np.random.uniform(-0.5, 1.0)
    wind_speed = max(1.5, min(8.0, base_wind + wind_variation))
    
    # Temperature: Higher near equator
    base_temp = 30.0 - abs(lat) * 0.5
    temp_variation = np.random.uniform(-2.0, 2.0)
    temperature = base_temp + temp_variation
    
    # Cloud/precipitation: Varies with location
    base_precip = 1.0 + (abs(lat) * 0.02)
    precip_variation = np.random.uniform(-0.3, 0.5)
    cloud_proxy = max(0.1, min(5.0, base_precip + precip_variation))
    
    # Generate 30 days of data
    mock_data = {
        "ALLSKY_SFC_SW_DWN": {},
        "WS10M": {},
        "T2M": {},
        "PRECTOTCORR": {},
    }
    
    for i in range(30):
        date_key = (datetime.now() - timedelta(days=29-i)).strftime("%Y%m%d")
        mock_data["ALLSKY_SFC_SW_DWN"][date_key] = round(solar_irradiance + np.random.uniform(-0.5, 0.5), 2)
        mock_data["WS10M"][date_key] = round(wind_speed + np.random.uniform(-0.5, 0.5), 2)
        mock_data["T2M"][date_key] = round(temperature + np.random.uniform(-1.5, 1.5), 2)
        mock_data["PRECTOTCORR"][date_key] = round(max(0, cloud_proxy + np.random.uniform(-0.5, 0.5)), 2)
    
    print(f"Using mock data - Sample solar: {solar_irradiance}, wind: {wind_speed}")
    
    return {
        "source": "Location-based Estimate (API unavailable)",
        "data": mock_data,
        "success": False,
    }


def extract_features(data: dict) -> dict:
    """Extract features from raw API data."""
    raw_data = data.get("data", {})
    
    # Extract values and filter out invalid ones
    irradiance_vals = [v for v in raw_data.get("ALLSKY_SFC_SW_DWN", {}).values() if isinstance(v, (int, float)) and v > -900]
    wind_vals = [v for v in raw_data.get("WS10M", {}).values() if isinstance(v, (int, float)) and v > -900]
    temp_vals = [v for v in raw_data.get("T2M", {}).values() if isinstance(v, (int, float)) and v > -900]
    precip_vals = [v for v in raw_data.get("PRECTOTCORR", {}).values() if isinstance(v, (int, float)) and v > -900]
    
    # Calculate means with fallbacks
    irradiance = float(np.mean(irradiance_vals)) if irradiance_vals else 4.5
    wind = float(np.mean(wind_vals)) if wind_vals else 3.5
    temp = float(np.mean(temp_vals)) if temp_vals else 25.0
    cloud_proxy = float(np.mean(precip_vals)) if precip_vals else 2.0
    
    print(f"Extracted features - Solar: {irradiance}, Wind: {wind}, Temp: {temp}, Cloud: {cloud_proxy}")
    
    return {
        "solar_irradiance": round(irradiance, 2),
        "wind_speed": round(wind, 2),
        "temperature": round(temp, 2),
        "cloud_proxy": round(cloud_proxy, 2),
    }


def get_location_data(lat: float, lon: float) -> tuple[dict, dict]:
    """Get raw API data and extracted features."""
    raw_data = fetch_nasa_power(lat, lon)
    features = extract_features(raw_data)
    return raw_data, features
