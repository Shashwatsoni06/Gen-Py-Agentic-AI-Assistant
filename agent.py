from dotenv import load_dotenv
import os
load_dotenv()




import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool
from tavily import TavilyClient

from image_generator import generateImage

load_dotenv()


# Tavily Internet Search
tavily_Client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def surfInternet(query: str) -> str:
    """
    Use this tool to search the internet for
    information, news and current events.
    """

    result = tavily_Client.search(query)

    return str(result)


# Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)


# Create AI Agent
agent = create_agent(
    model=model,

    tools=[
        surfInternet,
        generateImage
    ],

    system_prompt="""
    You are Gen-Py, an intelligent AI Discord assistant.

    Your capabilities include:

    1. Answering general questions.
    2. Searching the internet for current information.
    3. Generating AI images from text descriptions.

    Use surfInternet when the user asks for current
    information or internet searches.

    Use generateImage when the user asks to generate,
    create, draw or design an image.

    Generate one image per request.

    After generating an image successfully, provide
    a short confirmation.

    Never claim that an image was generated if the
    image generation tool failed.

    Always provide clean, accurate and well-formatted
    responses to the user.
    """
)
