import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv

load_dotenv()


#Eg1:-
#use any model i have used nvidia_nim/nvidia/nemotron-3.5-lightning-30b-a3b for this example
# root_agent = Agent(
#     model=LiteLlm(model="nvidia_nim/nvidia/nemotron-3.5-lightning-30b-a3b"),
#     name = "Jarvis",
#     description = "Jarvis is a helpful assistant for user questions",
#     instruction = "Answer user questions to the best of your kmowledge and abilities."
# )

#using multi agent to answer questions about the time and weather in a city.



#Eg2:-
# def get_weather(city: str) -> dict:
#     """Retrieves the current weather report for a specified city.

#     Args:
#         city (str): The name of the city for which to retrieve the weather report.

#     Returns:
#         dict: status and result or error msg.
#     """
#     if city.lower() == "new york":
#         return {
#             "status": "success",
#             "report": (
#                 "The weather in New York is sunny with a temperature of 25 degrees"
#                 " Celsius (77 degrees Fahrenheit)."
#             ),
#         }
#     else:
#         return {
#             "status": "error",
#             "error_message": f"Weather information for '{city}' is not available.",
#         }


# def get_current_time(city: str) -> dict:
#     """Returns the current time in a specified city.

#     Args:
#         city (str): The name of the city for which to retrieve the current time.

#     Returns:
#         dict: status and result or error msg.
#     """

#     if city.lower() == "new york":
#         tz_identifier = "America/New_York"
#     else:
#         return {
#             "status": "error",
#             "error_message": (
#                 f"Sorry, I don't have timezone information for {city}."
#             ),
#         }

#     tz = ZoneInfo(tz_identifier)
#     now = datetime.datetime.now(tz)
#     report = (
#         f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
#     )
#     return {"status": "success", "report": report}


# root_agent = Agent(
#     name="weather_time_agent",
#     model="gemini-flash-latest",
#     description=(
#         "Agent to answer questions about the time and weather in a city."
#     ),
#     instruction=(
#         "You are a helpful agent who can answer user questions about the time and weather in a city."
#     ),
#     tools=[get_weather, get_current_time],
# )

#Eg3:-
# Common multi agents
MODEL = LiteLlm(
    model="nvidia_nim/nvidia/nemotron-3.5-lightning-30b-a3b"
)

# Agent 1: Python Specialist
python_agent = Agent(
    name="python_agent",
    model=MODEL,
    description="Specialist in Python programming and debugging.",
    instruction="""
    You are a Python programming expert.
    Answer Python-related questions.
    Explain code step by step.
    Help users debug Python errors.
    Provide practical examples.
    """
)

# Agent 2: Mathematics Specialist
math_agent = Agent(
    name="math_agent",
    model=MODEL,
    description="Specialist in mathematics and calculations.",
    instruction="""
    You are a mathematics expert.
    Solve mathematical problems.
    Explain calculations step by step.
    Verify your answers before responding.
    """
)

# Agent 3: General Knowledge Specialist
general_agent = Agent(
    name="general_agent",
    model=MODEL,
    description="Specialist in general knowledge and everyday questions.",
    instruction="""
    You are a helpful general knowledge assistant.
    Answer questions about technology,
    science, education and everyday topics.
    Keep explanations simple and clear.
    """
)

# Root Agent: Jarvis
root_agent = Agent(
    name="jarvis",
    model=MODEL,
    description="Main coordinator for the multi-agent assistant.",
    instruction="""
    You are Jarvis, the main coordinator.

    You have three specialized agents:
    1. python_agent: Python programming and debugging.
    2. math_agent: Mathematics and calculations.
    3. general_agent: General knowledge and technology.

    Your responsibilities:
    - Understand the user's question.
    - Delegate the task to the most suitable agent.
    - Use the specialist's response.
    - Present a clear and helpful final answer.

    If a question involves multiple areas,
    delegate to the relevant agents as needed.
    """,
    sub_agents=[
        python_agent,
        math_agent,
        general_agent
    ]
)
