import json
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("gemini_api_key"))


import json
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
import logging

load_dotenv()

logger = logging.getLogger(__name__)

client = genai.Client(api_key=os.getenv("gemini_api_key"))


def get_nearby_pgs(latitude: float, longitude: float, radius_km: int, num_pgs: int):
    print(f"Fetching PGs for Lat: {latitude}, Lon: {longitude}, Radius: {radius_km} km, Num PGs: {num_pgs}")
    """
    Finds nearby Paying Guest accommodations using the Gemini model.

    Returns:
        A list of PG dictionaries. Returns [] if none found or on error.
    """
    try:
        prompt = (
            f"Find exactly {num_pgs} paying guest accommodations, hostels, or co-living spaces "
            f"within a {radius_km} km radius of latitude {latitude} and longitude {longitude}. "
            "Respond with **only** valid JSON (no markdown or explanations). "
            "Structure must be:\n"
            '''
            {
              "accommodations": [
                {
                  "name": "Example PG Name",
                  "address": "123 Example Street, City, State, Pin Code",
                  "rating": 4.5,
                  "reviewCount": 150,
                  "phoneNumber": "+91 12345 67890"
                }
              ]
            }
            '''
        )

        search_tool = types.Tool(google_search=types.GoogleSearch())
        maps_tool = types.Tool(google_maps=types.GoogleMaps())

        tool_cfg = types.ToolConfig(
            retrieval_config=types.RetrievalConfig(
                lat_lng=types.LatLng(latitude=latitude, longitude=longitude)
            )
        )

        config = types.GenerateContentConfig(
            tools=[search_tool, maps_tool],
            tool_config=tool_cfg,
        )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=config,
        )

        # ✅ Extract actual text safely
        response_text = response.candidates[0].content.parts[0].text.strip()
        logger.info(f"Raw Gemini response: {response_text[:200]}...")

        # 🧹 Clean out accidental markdown wrappers
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]

        # ✅ Parse JSON safely
        data = json.loads(response_text)
        accommodations = data.get("accommodations", [])

        if not isinstance(accommodations, list):
            logger.warning("Gemini response has invalid structure.")
            return []

        return accommodations

    except json.JSONDecodeError as e:
        logger.error(f"JSON decode failed: {e}")
        return []
    except Exception as e:
        logger.error(f"Gemini API error: {e}")
        return []
