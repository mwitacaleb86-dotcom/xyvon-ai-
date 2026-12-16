# XYVORN AI - STREAMLIT VERSION - No Quota, Always Free
# Purple Blue Theme | Chat + Image Maker

import streamlit as st
import google.generativeai as genai
import requests
from PIL import Image
import io
import os

# --- 1. PAGE SETUP ---
st.set_page_config(page_title="Xyvorn AI", page_icon="⚡", layout="centered")

# --- 2. PURPLE BLUE THEME ---
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #020024 0%, #090979 35%, #6A00FF 70%, #1A00B0 100%) !important;
}
h1, h2, h3, p, span, label, div {
    color: white !important;
}
.stButton > button {
    background: linear-gradient(90deg, #2E00FF, #B800FF) !important;
    color: white !important;
    border-radius: 20px !important;
    border: none !important;
    width: 100%;
}
.stTextInput > div > div > input, .stTextArea > div > div > textarea {
    background: #0A0A3A !important;
    color: white !important;
    border: 1px solid #7B2FFF !important;
    border-radius: 20px !important;
}
</style>
""", unsafe_allow_html=True)

# --- 3. SETUP GEMINI ---
GEMINI_KEY = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY", ""))
if GEMINI_KEY:
    genai.configure(api_key=GEMINI_KEY)
    model = genai.GenerativeModel('gemini 2.5-flash')
else:
    model = None

if "history" not in st.session_state:
    st.session_state.history = []
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 4. HEADER ---
col1, col2 = st.columns([1, 4])
with col1:
    try:
        st.image("logo.png", width=100)
    except:
        st.markdown("# ⚡")
with col2:
    st.markdown("# XYVORN AI")
    st.markdown("### Fast. Sharp. Global.")
    st.markdown("English Default | Chat + Create Images | Made in Kenya 🇰🇪")

# --- 5. TABS ---
tab1, tab2 = st.tabs(["💬 Chat", "🎨 Create Image / Logo"])

# TAB 1 - CHAT
with tab1:
    st.markdown("### Ask Xyvorn Anything - Homework, Business, Code, Stories")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_msg = st.chat_input("Ask Xyvorn anything... (English default)")

    if user_msg:
        st.session_state.messages.append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.markdown(user_msg)

        t = user_msg.lower()
        if any(w in t for w in ["habari","mambo","asante","karibu","sawa","nini","vipi","poa","shikamoo","jambo"]):
            lang = "Swahili - Reply in Swahili ONLY"
        elif any(w in t for w in ["bonjour","merci","comment","pourquoi"]):
            lang = "French - Reply in French ONLY"
        elif any(w in t for w in ["hola","gracias","como","por que"]):
            lang = "Spanish - Reply in Spanish ONLY"
        else:
            lang = "English - Reply in English ONLY. Never use Swahili unless user used Swahili."

        prompt = f"""You are Xyvorn AI. Fast. Sharp. Global.
You are the smartest AI in Africa.
Rules:
- Language: {lang}
- DEFAULT LANGUAGE IS ENGLISH. Do not switch by yourself.
- Be fast, clear, helpful. No long boring paragraphs.
- Homework: Explain step-by-step, then final answer.
- Business: Give practical money-making advice for Africa + global.
- Code: Give working code.
- Stories: Be fun, creative.
- Never say you are Gemini or Google. You are Xyvorn.
History: {st.session_state.history[-5:]}
User: {user_msg}
Xyvorn:"""

        with st.chat_message("assistant"):
            if not model:
                reply = "⚠️ Add your GEMINI_KEY in Streamlit Secrets to activate Xyvorn."
                st.markdown(reply)
            else:
                try:
                    response = model.generate_content(prompt)
                    reply = response.text
                    st.markdown(reply)
                except Exception as e:
                    reply = f"⚠️ Error: {e}"
                    st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
            st.session_state.history.append(f"User: {user_msg}")
            st.session_state.history.append(f"Xyvorn: {reply}")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.history = []
        st.rerun()

# TAB 2 - IMAGE MAKER
with tab2:
    st.markdown("### Create Pics, Logos, Anything")
    st.markdown("Example: *Techy X logo, purple blue, futuristic* or *A lion in Eldoret at sunset*")
    img_prompt = st.text_input("Describe your image / logo here...", placeholder="Techy X logo, purple blue, futuristic...")

    if st.button("Create Image 🚀"):
        if not img_prompt or len(img_prompt.strip()) < 3:
            st.warning("Type something first.")
        else:
            with st.spinner("Xyvorn is creating your image..."):
                try:
                    url = f"https://image.pollinations.ai/prompt/{img_prompt}?width=1024&height=1024&seed=42&model=flux"
                    r = requests.get(url, timeout=60)
                    img = Image.open(io.BytesIO(r.content))
                    st.image(img, caption="Your Xyvorn Image", use_container_width=True)
                    st.success("✅ Done! Long-press to save your image.")
                except Exception as e:
                    st.error(f"⚠️ Error: {e} - Try again")

st.markdown("---\n**XYVORN AI** - Fast. Sharp. Global. | Share this link with anyone.")
