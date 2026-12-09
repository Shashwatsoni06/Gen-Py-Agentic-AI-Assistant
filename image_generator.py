
import os
import requests
import base64

from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

MODEL = "@cf/black-forest-labs/flux-1-schnell"

URL = (
    f"https://api.cloudflare.com/client/v4/"
    f"accounts/{ACCOUNT_ID}/ai/run/{MODEL}"
)


@tool(response_format="content_and_artifact")
def generateImage(prompt: str):
    """
    Generate an AI image from a text description.
    Use this tool whenever the user asks to generate,
    create, draw or design an image.
    """

    if not ACCOUNT_ID or not API_TOKEN:
        raise ValueError("Cloudflare credentials are missing")

    response = requests.post(
        URL,
        headers={
            "Authorization": f"Bearer {API_TOKEN}",
            "Content-Type": "application/json"
        },
        json={
            "prompt": prompt[:2048],
            "steps": 4
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    image_base64 = data["result"]["image"]

    image_bytes = base64.b64decode(image_base64)

    return "Image generated successfully.", image_bytes


# Test image generation independently
if __name__ == "__main__":

    result = generateImage.invoke({
        "type": "tool_call",
        "name": "generateImage",
        "args": {
            "prompt": "A futuristic city at sunset, cinematic lighting"
        },
        "id": "test_001"
    })

    with open("test_image.jpg", "wb") as file:
        file.write(result.artifact)

    print("Image generated successfully!")
