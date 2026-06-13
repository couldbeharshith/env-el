"""ML model for renewable ranking."""

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from config import RANDOM_STATE


# Global model cache
_model_cache = None
_scaler_cache = None


def generate_synthetic_training_data(n_samples: int = 500) -> tuple[np.ndarray, np.ndarray]:
    """Generate synthetic training data with more variance."""
    np.random.seed(RANDOM_STATE)
    
    # Solar-favorable: High irradiance, low wind, moderate temp, low cloud
    solar_samples = np.random.randn(n_samples // 2, 4) * np.array([1.2, 0.8, 3.0, 0.5])
    solar_samples[:, 0] += 6.0  # High solar irradiance
    solar_samples[:, 1] += 2.5  # Moderate wind
    solar_samples[:, 2] += 25.0  # Temperature
    solar_samples[:, 3] += 0.3  # Low cloud/rain
    solar_labels = np.zeros(n_samples // 2)
    
    # Wind-favorable: Low-moderate irradiance, high wind, varied temp, more cloud
    wind_samples = np.random.randn(n_samples // 2, 4) * np.array([1.0, 1.5, 3.0, 0.8])
    wind_samples[:, 0] += 4.0  # Lower solar irradiance
    wind_samples[:, 1] += 5.5  # High wind speed
    wind_samples[:, 2] += 22.0  # Temperature
    wind_samples[:, 3] += 1.5  # More cloud/rain
    wind_labels = np.ones(n_samples // 2)
    
    X = np.vstack([solar_samples, wind_samples])
    y = np.hstack([solar_labels, wind_labels])
    
    # Shuffle
    indices = np.arange(len(X))
    np.random.shuffle(indices)
    X, y = X[indices], y[indices]
    
    return X, y


def get_trained_model() -> tuple[RandomForestClassifier, StandardScaler]:
    """Get or train Random Forest classifier (cached)."""
    global _model_cache, _scaler_cache
    
    if _model_cache is None or _scaler_cache is None:
        X, y = generate_synthetic_training_data(n_samples=500)
        
        _scaler_cache = StandardScaler()
        X_scaled = _scaler_cache.fit_transform(X)
        
        _model_cache = RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )
        _model_cache.fit(X_scaled, y)
    
    return _model_cache, _scaler_cache


def rank_renewable(features: dict) -> dict:
    """Rank Solar vs Wind based on features."""
    model, scaler = get_trained_model()
    
    feature_vector = np.array([
        features["solar_irradiance"],
        features["wind_speed"],
        features["temperature"],
        features["cloud_proxy"],
    ]).reshape(1, -1)
    
    feature_scaled = scaler.transform(feature_vector)
    prediction = model.predict(feature_scaled)[0]
    probabilities = model.predict_proba(feature_scaled)[0]
    
    if prediction == 0:
        ranking = ["Solar", "Wind"]
        solar_score, wind_score = probabilities[0], probabilities[1]
    else:
        ranking = ["Wind", "Solar"]
        wind_score, solar_score = probabilities[1], probabilities[0]
    
    return {
        "ranking": ranking,
        "scores": {
            "Solar": round(float(solar_score) * 100, 1),
            "Wind": round(float(wind_score) * 100, 1),
        },
        "top": ranking[0],
    }

