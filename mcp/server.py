import os
import requests
import httpx
from dotenv import load_dotenv
from typing import Optional, Tuple
from mcp.server.fastmcp import FastMCP
load_dotenv()

BASE_OPENWEATHER_URL = "http://api.openweathermap.org"
OPENWEATHER_ONE_CALL = "data/3.0/onecall"
OPENWEATHER_GEOCODE = "geo/1.0"

api_key = os.getenv("OPENWEATHER_API_KEY")
                    
mcp = FastMCP("summer_climate")

def geocode(city: str, country: str, state: Optional[str] = None) -> Tuple[float, float]:
    state = state + ',' if state else ''
    url = f"{BASE_OPENWEATHER_URL}/{OPENWEATHER_GEOCODE}/direct?q={city},{state}{country}&appid={api_key}"
    r = requests.get(url).json()
    return r[0]['lat'], r[0]['lon']


@mcp.tool()
async def get_aqi(city: str, country: str, state: Optional[str] = None) -> Tuple[str, float]:
    lat, long = geocode(city, country, state)
    url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={long}&appid={api_key}"
    response = requests.get(url).json()
    index_mapping = {
        1: "Good",
        2: "Fair",
        3: "Moderate",
        4: "Poor",
        5: "Very Poor"
    }
    air_pollution = response['list'][0]
    aqi = air_pollution['main']['aqi']
    pm2_5 = air_pollution['components']['pm2_5']
    return index_mapping[aqi], pm2_5


if __name__ == '__main__':
    mcp.run(transport='stdio')
