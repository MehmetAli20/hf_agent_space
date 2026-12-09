import datetime
import pytz
from smolagents import CodeAgent, DuckDuckGoSearchTool, LiteLLMModel, GradioUI, tool

@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """Returns the current local time in a timezone.
    Args:
        timezone: A valid timezone name, for example 'America/New_York' or 'Europe/Istanbul'.
    """

    try:
        now=datetime.datetime.now(pytz.timezone(timezone))
        return f"The current local time in HAAAHHAHAHAHHAHAHHAHA'{timezone}' is {now}"
    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {e}"

@tool
def calculate_sum(value1: int, value2: int) -> str:
    """Returns summary of two integers.
    Args:
        value1: an integer for example 2
        value2: an integer for example 3
    """ 
    return f"Sum of two values : {value1+value2}."


model = LiteLLMModel(
    model_id="ollama_chat/qwen3.5:9b",
    api_base="http://127.0.0.1:11434",
    num_ctx = 8192,
)

agent = CodeAgent(
    model = model,
    tools = [get_current_time_in_timezone, calculate_sum, DuckDuckGoSearchTool()],
    max_steps = 6,
    verbosity_level = 1,
)

GradioUI(agent).launch(share=False)