"""FastAPI backend - Renewable Energy Optimizer."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

from data_fetcher import get_location_data
from model import rank_renewable
from llm_explainer import get_llm_explanation

load_dotenv()

app = FastAPI(title="RenewOpt API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class LocationInput(BaseModel):
    latitude: float
    longitude: float


class RankingResponse(BaseModel):
    ranking: list[str]
    scores: dict
    top: str
    features: dict
    explanation: str
    secondary_explanation: str
    data_source: str


@app.get("/health")
def health():
    """Health check."""
    return {"status": "ok"}


@app.post("/rank", response_model=RankingResponse)
def rank_location(location: LocationInput):
    """
    Rank renewable energy options for a location.
    """
    try:
        # Validate
        if not (-90 <= location.latitude <= 90):
            raise ValueError("Latitude must be between -90 and 90")
        if not (-180 <= location.longitude <= 180):
            raise ValueError("Longitude must be between -180 and 180")
        
        # Fetch data
        raw_data, features = get_location_data(location.latitude, location.longitude)
        
        # Get ranking
        result = rank_renewable(features)
        
        # Get explanations for both
        top_explanation = get_llm_explanation(result["top"], features, result["scores"])
        secondary = result["ranking"][1]
        secondary_explanation = get_llm_explanation(secondary, features, result["scores"])
        
        return RankingResponse(
            ranking=result["ranking"],
            scores=result["scores"],
            top=result["top"],
            features=features,
            explanation=top_explanation,
            secondary_explanation=secondary_explanation,
            data_source=raw_data["source"],
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
