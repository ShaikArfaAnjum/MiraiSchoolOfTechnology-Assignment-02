import streamlit as st
import google.generativeai as genai

# ==========================================================
# Configure Gemini API
# ==========================================================
GEMINI_API_KEY = "YOUR_API_KEY_HERE"

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# ==========================================================
# Page Configuration
# ==========================================================
st.set_page_config(
    page_title="AI Multiverse",
    page_icon="🤖",
    layout="wide"
)

# ==========================================================
# Sidebar
# ==========================================================
st.sidebar.title("⚙️ App Settings")

personality = st.sidebar.selectbox(
    "Choose AI Personality",
    [
        "Expert Hacker",
        "Friendly Teacher",
        "Motivational Coach",
        "Panicked College Student at 3 AM",
        "1920s Mafia Boss",
        "Highly Sarcastic Fitness Coach"
    ]
)

intensity = st.sidebar.slider(
    "Intensity Level",
    min_value=1,
    max_value=10,
    value=5
)

st.sidebar.markdown("---")
st.sidebar.info("Powered by Google Gemini")

# ==========================================================
# Dynamic Avatar
# ==========================================================
if personality == "Expert Hacker":
    bot_avatar = "💻"

elif personality == "Friendly Teacher":
    bot_avatar = "📚"

elif personality == "Motivational Coach":
    bot_avatar = "🔥"

elif personality == "Panicked College Student at 3 AM":
    bot_avatar = "😱"

elif personality == "1920s Mafia Boss":
    bot_avatar = "🕴️"

elif personality == "Highly Sarcastic Fitness Coach":
    bot_avatar = "🏋️"

else:
    bot_avatar = "🤖"

# ==========================================================
# Main UI
# ==========================================================
st.title("🤖 AI Multiverse")

st.caption("Chat with AI personalities powered by Google Gemini.")

user_message = st.chat_input("Type your message...")

# ==========================================================
# Chat
# ==========================================================
if user_message:

    ai_instructions = f"""
You are role-playing as **{personality}**.

Never break character.

Speak exactly like this personality.

Intensity Level: {intensity}/10.

If the intensity is low (1-3), be subtle.
If the intensity is medium (4-7), clearly show the personality.
If the intensity is high (8-10), fully immerse yourself in the role, including speech style, expressions, and attitude.

Always answer safely and refuse requests involving illegal or harmful activities, but stay in character while refusing.

User message:
{user_message}
"""
    response = model.generate_content(ai_instructions)

    with st.chat_message("user"):
        st.write(user_message)

    with st.chat_message(
        "assistant",
        avatar=bot_avatar
    ):
        st.write(response.text)