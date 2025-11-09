# api.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from gemini_client import get_nearby_pgs
import logging
import traceback
import os

# --- Load environment variables ---
load_dotenv()

# --- Configure logging ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("pg_finder.log"),  # logs to file
        logging.StreamHandler()                # logs to console
    ]
)

logger = logging.getLogger(__name__)

# --- Initialize FastAPI app ---
app = FastAPI(
    title="Nestly PG Finder API",
    description="An API to find paying guest accommodations using Google's Gemini Model.",
    version="1.0.0",
)

# --- Pydantic request model ---
class SearchRequest(BaseModel):
    latitude: float = Field(..., description="User's latitude")
    longitude: float = Field(..., description="User's longitude")
    radius_km: int = Field(..., gt=0, le=50, description="Search radius in kilometers (max 50 km)")
    num_pgs: int = Field(..., gt=0, le=50, description="Number of PGs to return (max 50)")


# --- API Route ---
@app.post("/find-pgs", summary="Find PGs near a location")
async def find_pgs(request: SearchRequest):
    """
    Accepts user's location and search preferences, finds nearby PGs,
    and returns them as a JSON response.
    """
    try:
        logger.info(
            f"Request received → Lat: {request.latitude}, Lon: {request.longitude}, "
            f"Radius: {request.radius_km} km, Limit: {request.num_pgs}"
        )

        accommodations_list = get_nearby_pgs(
            latitude=request.latitude,
            longitude=request.longitude,
            radius_km=request.radius_km,
            num_pgs=request.num_pgs
        )

        print(accommodations_list)
        print(type(accommodations_list))

        if not accommodations_list:
            logger.warning("No accommodations found.")
            raise HTTPException(status_code=404, detail="No accommodations found.")

        logger.info(f"Returning {len(accommodations_list)} PGs.")
        return {"accommodations": accommodations_list}

    except HTTPException as e:
        raise e
    except Exception as e:
        logger.error(f"Error while fetching PGs: {str(e)}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Internal Server Error. Please try again later.")


# --- Entry point for local run ---
if __name__ == "__main__":
    import uvicorn
    logger.info("Starting Nestly PG Finder API...")
    uvicorn.run("api:app", host="0.0.0.0", port=int(os.getenv("PORT", 8000)), reload=True)
