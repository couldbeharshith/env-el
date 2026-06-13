# RenewOpt Backend Technical Report

## Data Collection
- **NASA POWER API**: Fetches 30 days of historical weather data
- **Parameters**: Solar irradiance, wind speed, temperature, cloud cover proxy
- **Fallback**: Location-based synthetic data when API unavailable
- **Processing**: Averages daily values, filters invalid entries (-999 fill values)

## Machine Learning Model
- **Algorithm**: Random Forest Classifier (100 trees, depth 8)
- **Training**: 500 synthetic samples with realistic feature distributions
- **Features**: 
  - Solar irradiance (kWh/m²/day)
  - Wind speed (m/s)
  - Temperature (°C)
  - Cloud proxy / precipitation (mm)
- **Output**: Binary classification (Solar vs Wind) with confidence scores
- **Optimization**: Model cached on first use, StandardScaler normalization

## Training Data Characteristics
- **Solar-favorable**: High irradiance (6.0), moderate wind (2.5), low cloud (0.3)
- **Wind-favorable**: Lower irradiance (4.0), high wind (5.5), higher cloud (1.5)
- **Variance**: Realistic variations in temperature and weather patterns

## LLM Integration
- **Provider**: Groq (Llama 3.3 70B)
- **Purpose**: Generate user-friendly explanations for rankings
- **Approach**: Separate explanations for both top and secondary choices
- **Output**: Single-sentence, concise reasoning based on environmental data

## API Architecture
- **Framework**: FastAPI with CORS support
- **Endpoint**: POST /rank - accepts lat/lon, returns ranking with scores
- **Response**: Includes rankings, confidence scores, features, and explanations
- **Error Handling**: Validates coordinates, graceful degradation to mock data
