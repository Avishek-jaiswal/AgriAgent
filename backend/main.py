
from datetime import date
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# Database imports
from database.weather_history import (
    get_weather_history,
    initialize_database,
    record_weather_search,
)

from database.farm_database import (
    initialize_farm_database,
    register_farm,
    get_all_farms,
)

# Tool imports
from tools.weather_tool import get_weather
from tools.agriculture_engine import analyze_crop_weather


# --------------------------------------------------
# FARM REQUEST MODEL
# --------------------------------------------------

class FarmCreate(BaseModel):
    farm_name: str = Field(min_length=1)
    location: str = Field(min_length=1)
    country: str = Field(min_length=1)
    crop_type: str = Field(min_length=1)
    land_area: float = Field(gt=0)
    planting_date: date
    growth_stage: str = "Planned"


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    initialize_database()
    initialize_farm_database()
    yield


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="AgriAgent API",
    description="Intelligent AI Farming Assistant",
    version="1.0.0",
    lifespan=lifespan,
)


# --------------------------------------------------
# FRONTEND CONNECTION (CORS)
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# HOME API
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "AgriAgent Backend is running!",
        "status": "success",
    }


# --------------------------------------------------
# HEALTH CHECK API
# --------------------------------------------------

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AgriAgent",
    }


# --------------------------------------------------
# WEATHER API
# --------------------------------------------------

@app.get("/api/weather")
def weather(location: str = "Bengaluru"):

    result = get_weather(location)

    if "error" in result:
        raise HTTPException(
            status_code=404,
            detail=result["error"],
        )

    record_weather_search(result)

    return result


# --------------------------------------------------
# WEATHER HISTORY API
# --------------------------------------------------

@app.get("/api/weather/history")
def weather_history(
    limit: int = Query(default=10, ge=1, le=100)
):
    return {
        "history": get_weather_history(limit)
    }


# --------------------------------------------------
# AGRICULTURAL ADVISORY API
# --------------------------------------------------

@app.get("/api/agriculture/advisory")
def agriculture_advisory(
    location: str = "Gaur",
    crop: str = "rice",
):

    # Get weather information
    weather_data = get_weather(location)

    if "error" in weather_data:
        raise HTTPException(
            status_code=404,
            detail=weather_data["error"],
        )

    # Analyze weather based on crop
    advisory = analyze_crop_weather(
        weather=weather_data,
        crop=crop,
    )

    if "error" in advisory:
        raise HTTPException(
            status_code=400,
            detail=advisory["error"],
        )

    return {
        "location": weather_data["location"],
        "country": weather_data.get("country"),
        "weather": weather_data,
        "agricultural_advisory": advisory,
    }


# --------------------------------------------------
# REGISTER A NEW FARM
# --------------------------------------------------

@app.post("/api/farms")
def create_farm(farm: FarmCreate):

    farm_data = {
        "farm_name": farm.farm_name,
        "location": farm.location,
        "country": farm.country,
        "crop_type": farm.crop_type,
        "land_area": farm.land_area,
        "planting_date": farm.planting_date.isoformat(),
        "growth_stage": farm.growth_stage,
    }

    farm_id = register_farm(farm_data)

    return {
        "message": "Farm registered successfully!",
        "farm_id": farm_id,
        "farm": farm_data,
    }


# --------------------------------------------------
# GET ALL REGISTERED FARMS
# --------------------------------------------------

@app.get("/api/farms")
def list_farms():

    farms = get_all_farms()

    return {
        "total_farms": len(farms),
        "farms": farms,
    }
