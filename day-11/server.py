from fastmcp import FastMCP
import datetime.

mcp = FastMCP("DAY_08 MCP Server")

@mcp.tool()
def get_time():
    """ 
    Get the current time of user

    """
    return datetime.datetime.now().time()

@mcp.tool()
def get_weather(city: str = "Nagpur"):
    """
    Get the current weather of city.

    """

    weather = requests.get(f"https://wttr.in/{city}?format=%C+%t")
    if weather.status_code == 200:
        return weather.text
    else:
        return "Unable to fetch weather data."
