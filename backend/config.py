"""Configuration."""

import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

POWER_API_BASE = "https://power.larc.nasa.gov/api/temporal/daily/point"
POWER_PARAMS = "ALLSKY_SFC_SW_DWN,WS10M,T2M,PRECTOTCORR"
POWER_COMMUNITY = "RE"

RANDOM_STATE = 42

MOCK_DATA = {
    "ALLSKY_SFC_SW_DWN": [4.2, 4.5, 3.8, 5.1, 4.0],
    "WS10M": [3.5, 4.2, 2.8, 5.0, 3.2],
    "T2M": [25.0, 26.5, 24.0, 27.0, 25.5],
    "PRECTOTCORR": [0.5, 0.2, 1.0, 0.0, 0.3],
}
