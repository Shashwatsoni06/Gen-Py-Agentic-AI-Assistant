# 🤖 Gen-Py | Multi-Tool Agentic AI Assistant

**Ask. Explore. Create.**

An end-to-end agentic AI assistant that integrates conversational intelligence, real-time web search and AI-powered image generation through a unified interface. Built with LangChain and Google Gemini, Gen-Py supports both a Streamlit web application and a Discord bot.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Agentic_AI-1C3C3C)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?logo=streamlit&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-Bot-5865F2?logo=discord&logoColor=white)
![Cloudflare](https://img.shields.io/badge/Cloudflare-Workers_AI-F38020?logo=cloudflare&logoColor=white)

[**Live Demo**](https://gen-py-agentic-ai-assistant-tkg3vq5hpybb2vlxvxsfu9.streamlit.app/) · [**Source Code**](https://github.com/Shashwatsoni06/Gen-Py-Agentic-AI-Assistant)

## 📌 Project Overview

Gen-Py is designed to bring multiple AI capabilities into a single conversational experience. Instead of requiring users to select a tool manually, a LangChain agent interprets natural-language requests and selects an appropriate tool when needed.

The project demonstrates LLM integration, agent orchestration, function calling, external API integration, session-based conversational context, multimodal output handling and cloud deployment.

## ✨ Key Features

| Feature | Description |
| --- | --- |
| Conversational AI | Answers questions, explains concepts and assists with programming using Google Gemini. |
| Intelligent tool selection | Uses LangChain to select tools based on user requests. |
| Real-time web search | Integrates Tavily to retrieve current online information. |
| AI image generation | Generates images from text prompts using Cloudflare Workers AI and FLUX.1 Schnell. |
| Conversational context | Retains recent conversation turns within the Streamlit session. |
| Image downloads | Allows users to download generated images from the web interface. |
| Discord integration | Supports text responses and generated image attachments through a Discord bot. |
| Web interface | Provides a dark-themed, interactive Streamlit chat experience. |
| Credential management | Uses environment variables locally and Streamlit Secrets in production. |

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User] --> S[Streamlit Web App]
    U --> D[Discord Bot]
    S --> A[LangChain Agent]
    D --> A
    A <--> G[Google Gemini]
    A <--> T[Tavily Search Tool]
    A <--> C[Cloudflare FLUX Image Tool]
    A --> R[Response Processing]
    R --> S
    R --> D
```

### How It Works

1. The user submits a natural-language prompt through Streamlit or Discord.
2. The LangChain agent uses Gemini to interpret the request and determine whether a tool is needed.
3. For current information, the agent can invoke Tavily Search. For image requests, it can invoke the Cloudflare image-generation tool.
4. Generated image data is decoded into bytes and returned as a LangChain tool artifact.
5. The frontend extracts the final text response and any generated images, then presents them to the user.

## 🛠️ Technology Stack

| Layer | Technology |
| --- | --- |
| Programming language | Python |
| LLM | Google Gemini |
| Agent orchestration | LangChain |
| Web search | Tavily API |
| Image generation | Cloudflare Workers AI — FLUX.1 Schnell |
| Web frontend | Streamlit, custom CSS |
| Discord integration | discord.py |
| HTTP integration | Requests |
| Configuration | python-dotenv, Streamlit Secrets |
| Version control | Git, GitHub |
| Web deployment | Streamlit Community Cloud |

## 📂 Project Structure

```text
Gen-Py-Agentic-AI-Assistant/
├── .streamlit/
│   └── config.toml          # Streamlit theme configuration
├── agent.py                 # LLM and tool orchestration
├── app.py                   # Streamlit chat interface
├── bot.py                   # Discord bot interface
├── image_generator.py       # Cloudflare image-generation tool
├── requirements.txt         # Python dependencies
├── .gitignore               # Excludes credentials and local files
└── README.md                # Project documentation
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Gen-Py-Agentic-AI-Assistant
```

### 2. Create a virtual environment

Python 3.12 is recommended to match the local development environment.

```bash
python -m venv venv
```

Activate it using Windows Git Bash:

```bash
source venv/Scripts/activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id
DISCORD_API_KEY=your_discord_bot_token
```

The Discord token is only required when running the Discord bot. Never commit real credentials to GitHub.

### 5. Run the Streamlit application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

### 6. Run the Discord bot (optional)

Create a bot in the Discord Developer Portal, enable the Message Content Intent, and invite it to a server with the necessary messaging and attachment permissions.

```bash
python bot.py
```

Keep the bot process running while using Discord.

## 💬 Example Prompts

| Capability | Example prompt |
| --- | --- |
| Conversational AI | Explain how transformer models work in simple terms. |
| Web search | Search the internet for recent developments in artificial intelligence. |
| Image generation | Generate a cinematic image of a futuristic Mumbai in 2050. |
| Coding assistance | Write a Python function to detect outliers in a dataset. |
| Follow-up conversation | Explain your previous answer with a practical example. |

## ☁️ Cloud Deployment

The web application is deployed on Streamlit Community Cloud using this GitHub repository and `app.py` as the entry point. API credentials are configured through Streamlit Secrets rather than committed to the repository.

**Live application:** [Open Gen-Py](https://gen-py-agentic-ai-assistant-tkg3vq5hpybb2vlxvxsfu9.streamlit.app/)

The Discord bot is a separate long-running process; the Streamlit deployment does not host the Discord Gateway connection.

## 🔒 Limitations and Responsible Usage

- AI-generated responses may contain inaccuracies; verify important information independently.
- API availability, latency and usage quotas depend on the external providers.
- Conversational context is session-based and is not permanent cross-session memory.
- Public deployment should include authentication or rate limiting to prevent API quota abuse.
- The application may need to wake up after inactivity on Streamlit Community Cloud.

## 🔮 Future Enhancements

- Persistent conversation storage and retrieval-augmented generation (RAG).
- Streaming responses and improved tool-execution feedback.
- User authentication, rate limiting and API usage monitoring.
- Document analysis and additional multimodal capabilities.
- Automated testing and continuous integration.
- Dedicated cloud hosting for the Discord bot.

## 👨‍💻 Developer

**Shashwat Soni** — Data Science & Generative AI

[GitHub](https://github.com/Shashwatsoni06) · [LinkedIn](www.linkedin.com/in/shashwat-soni-b3a1ba233)

If you find this project useful, consider giving the repository a ⭐.
