# Summer Chatbot

**Goal**: 

To create a chatbot that gives information about inclement summer weather and climate/atmospheric conditions, and gives tips on how to exercise caution when you are outside during the day.


## MCP Server
MCP server will return the following tools:
- `get_aqi`: Get air quality index and PM2.5 information using OpenWeather API
- `get_current_weather`: Get current weather information using OpenWeather API. It returns temperature, humidity, UV index, and any weather alerts in the area.

## MCP Client
`MCPClient` object that connects to the server and fetches tools. The tools are returned as Langchain compatible tools using `load_mcp_tools` from Langchain's MCP Adapter.


## Model
I am using Anthropic's Claude model `claude-sonnet-4-20250514`.


## How it works
I am using `uv` as the environment package manager for this project. In the `main.py` file, the main logic creates an instance of the MCP Client to connect to our MCP server, and then creates a ReAct agent which calls the tools fetched from MCP.

The question given as input to our agent was the following:

```
Given the current weather and air quality in Doha, Qatar right now, should I go running outside?
```

The following answer was returned. As we can see, the agent was smart enough to call the necessary weather tools from the MCP server.

```
[08/23/25 00:05:36] INFO     Processing request of type ListToolsRequest                                                    server.py:624
[08/23/25 00:05:40] INFO     Processing request of type CallToolRequest                                                     server.py:624
[08/23/25 00:05:43] INFO     Processing request of type CallToolRequest                                                     server.py:624
================================ Human Message =================================

Given the current weather and air quality in Doha, Qatar right now, should I go running outside?
================================== Ai Message ==================================

[{'text': "I'd be happy to help you decide whether it's suitable for running outside in Doha, Qatar right now. Let me check both the current weather conditions and the air quality for you.", 'type': 'text'}, {'id': 'toolu_01XkBXHR9iMEaeVfvmHFYsx1', 'input': {'city': 'Doha', 'country': 'Qatar'}, 'name': 'get_current_weather', 'type': 'tool_use'}]
Tool Calls:
  get_current_weather (toolu_01XkBXHR9iMEaeVfvmHFYsx1)
 Call ID: toolu_01XkBXHR9iMEaeVfvmHFYsx1
  Args:
    city: Doha
    country: Qatar
================================= Tool Message =================================
Name: get_current_weather

{
  "temperature": 307.3,
  "humidity": 64,
  "uv_index": 1.14,
  "alerts": []
}
================================== Ai Message ==================================

[{'id': 'toolu_01NfjZZFzAtov7K9rekmKvXu', 'input': {'city': 'Doha', 'country': 'Qatar'}, 'name': 'get_aqi', 'type': 'tool_use'}]
Tool Calls:
  get_aqi (toolu_01NfjZZFzAtov7K9rekmKvXu)
 Call ID: toolu_01NfjZZFzAtov7K9rekmKvXu
  Args:
    city: Doha
    country: Qatar
================================= Tool Message =================================
Name: get_aqi

["Very Poor", "89.52"]
================================== Ai Message ==================================

Based on the current conditions in Doha, Qatar:

**Weather:**
- Temperature: 34.15°C (93.47°F) - Quite hot
- Humidity: 64% - High humidity
- UV Index: 1.14 - Low UV radiation (likely because it's evening/night)
- Weather Alerts: None

**Air Quality:**
- Status: Very Poor
- AQI Value: 89.52

**Recommendation:**
I would not recommend running outside right now. Here's why:
- The combination of high temperature (34°C/93°F) and high humidity (64%) creates conditions that can lead to heat-related illnesses like heat exhaustion or heat stroke.
- The "Very Poor" air quality means pollution levels are high, which can irritate your respiratory system and make breathing difficult during exercise.

If you still want to exercise, consider:
1. Waiting for cooler times of day (early morning)
2. Running indoors on a treadmill
3. Choosing a lower-intensity workout today
4. Using an indoor gym facility

Your health should be the priority, and these conditions aren't ideal for outdoor running.
```

## How to run
Once you activate the `uv` environment, you can run `uv run main.py` in the terminal.