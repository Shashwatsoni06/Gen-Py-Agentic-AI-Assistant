
from dotenv import load_dotenv
import os
import io
import discord

load_dotenv()

from agent import agent
from langchain.messages import HumanMessage, ToolMessage


intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():

    print(f"Bot is online as {client.user}")


@client.event
async def on_message(message):

    # Ignore messages from bots
    if message.author.bot:
        return

    content = message.content

    if not content.strip():
        return

    try:

        async with message.channel.typing():

            response = await agent.ainvoke({
                "messages": [
                    HumanMessage(content=content)
                ]
            })

            # Check for generated images
            for msg in response["messages"]:

                if (
                    isinstance(msg, ToolMessage)
                    and msg.name == "generateImage"
                    and isinstance(msg.artifact, bytes)
                ):

                    image_file = discord.File(
                        io.BytesIO(msg.artifact),
                        filename="generated_image.jpg"
                    )

                    await message.channel.send(
                        file=image_file
                    )

            # Extract the final text response
            agent_message = response["messages"][-1].text

            # Handle Discord's character limit
            if agent_message.strip():

                for i in range(0, len(agent_message), 2000):

                    await message.channel.send(
                        agent_message[i:i + 2000]
                    )

    except Exception as e:

        print(f"Error: {e}")

        await message.channel.send(
            "Sorry, I encountered an error. "
            "Please try again."
        )


client.run(os.getenv("DISCORD_API_KEY"))
