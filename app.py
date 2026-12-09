
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from agent import agent
from langchain.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

# ----------------------------------------
# PAGE CONFIGURATION
# ----------------------------------------

st.set_page_config(
    page_title="Gen-Py | Agentic AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------
# CUSTOM CSS
# ----------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0d1117;
    color: #e6edf3;
}

[data-testid="stSidebar"] {
    background-color: #161b22;
    border-right: 1px solid #30363d;
}

.block-container {
    max-width: 1000px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

.hero-title {
    font-size: 3.2rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(
        90deg, #a78bfa, #60a5fa, #c084fc
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    text-align: center;
    color: #8b949e;
    font-size: 1.1rem;
    margin-bottom: 35px;
}

.feature-card {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 16px;
    min-height: 140px;
}

.feature-card h3 {
    color: #e6edf3;
    margin-bottom: 8px;
}

.feature-card p {
    color: #8b949e;
    font-size: 14px;
}

.stButton > button {
    border-radius: 10px;
    width: 100%;
}

[data-testid="stChatMessage"] {
    background-color: #161b22;
    border: 1px solid #21262d;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------------
# SESSION STATE
# ----------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent_history" not in st.session_state:
    st.session_state.agent_history = []

# ----------------------------------------
# SIDEBAR
# ----------------------------------------

with st.sidebar:

    st.title("🤖 Gen-Py")

    st.caption("MULTI-TOOL AGENTIC AI")

    if st.button(
        "＋ New Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.session_state.agent_history = []
        st.rerun()

    st.divider()

    st.subheader("Capabilities")

    st.markdown("""
    - 💬 Intelligent Conversations
    - 🌐 Real-Time Web Search
    - 🎨 AI Image Generation
    - 💻 Code Assistance
    - 🧠 Conversational Memory
    """)

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - Google Gemini
    - LangChain
    - Tavily Search
    - Cloudflare Workers AI
    - Streamlit
    - Discord.py
    """)

    st.divider()

    st.subheader("About the Developer")

    st.markdown("**Shashwat Soni**")
    st.caption("Data Science | Generative AI")

    st.divider()

    st.caption("Gen-Py AI • Version 1.0")

# ----------------------------------------
# WELCOME SCREEN
# ----------------------------------------

if not st.session_state.messages:

    st.markdown(
        '<div class="hero-title">Meet Gen-Py AI</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero-subtitle">
        One intelligent assistant. Multiple capabilities.
        <br>Ask anything, explore the web, or create images.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h3>🌐 Explore the Web</h3>
            <p>Discover real-time information,
            latest news and research.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>💻 Code Assistant</h3>
            <p>Generate, understand and debug
            programming code.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h3>🎨 Generate Images</h3>
            <p>Transform your imagination into
            AI-generated artwork.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>🧠 Ask Anything</h3>
            <p>Explore ideas, solve problems and
            learn new concepts.</p>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------------------
# DISPLAY CHAT HISTORY
# ----------------------------------------

for index, message in enumerate(
    st.session_state.messages
):

    with st.chat_message(message["role"]):

        if message.get("content"):
            st.markdown(message["content"])

        for image_index, image in enumerate(
            message.get("images", [])
        ):

            st.image(image)

            st.download_button(
                label="⬇ Download Image",
                data=image,
                file_name="genpy_image.jpg",
                mime="image/jpeg",
                key=f"history_{index}_{image_index}"
            )

# ----------------------------------------
# CHAT INPUT
# ----------------------------------------

prompt = st.chat_input(
    "Message Gen-Py AI..."
)

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Gen-Py is thinking..."
            ):

                history = (
                    st.session_state.agent_history[-12:]
                    + [HumanMessage(content=prompt)]
                )

                response = agent.invoke({
                    "messages": history
                })

                generated_images = []

                new_messages = response["messages"][
                    len(history):
                ]

                # Extract generated images
                for msg in new_messages:

                    if (
                        isinstance(msg, ToolMessage)
                        and msg.name == "generateImage"
                        and isinstance(msg.artifact, bytes)
                    ):
                        generated_images.append(
                            msg.artifact
                        )

                # Extract AI text response
                final_message = response["messages"][-1]

                answer = final_message.text

            # Display generated images
            for index, image in enumerate(
                generated_images
            ):

                st.image(image)

                st.download_button(
                    label="⬇ Download Image",
                    data=image,
                    file_name="genpy_image.jpg",
                    mime="image/jpeg",
                    key=f"new_image_{index}"
                )

            # Display text response
            if answer:
                st.markdown(answer)

            # Save conversational memory
            st.session_state.agent_history.extend([
                HumanMessage(content=prompt),
                AIMessage(
                    content=answer or "Image generated."
                )
            ])

            # Save display history
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "images": generated_images
            })

        except Exception as e:

            st.error(
                "Something went wrong. "
                "Please try again."
            )

            # Error details for local debugging
            print(f"Gen-Py Error: {e}")
