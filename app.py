# XYVORN AI - FINAL FIXED - GEMINI 3 + VISIBLE RESPONSE + LEOPARD APPY 🐆
import streamlit as st
from google import genai
import requests
from PIL import Image
import io
import os
import time

st.set_page_config(page_title="Xyvorn AI", page_icon="🐆", layout="centered")

st.markdown("""
<style>
.block-container { padding-top: 1rem !important; padding-bottom: 5rem !important; max-width: 500px !important; }
.stApp { background: linear-gradient(135deg, #020024 0%, #090979 35%, #6A00FF 70%, #1A00B0 100%) !important; }
/* FORCE ALL TEXT VISIBLE - BLACK BUBBLES */
div[data-testid="stChatMessage"] {
    background: #000000 !important;
    border: 2px solid #FFB300 !important;
    border-radius: 18px !important;
    padding: 12px !important;
    margin-bottom: 10px !important;
}
div[data-testid="stChatMessage"] p, div[data-testid="stChatMessage"] li, div[data-testid="stChatMessage"] span, div[data-testid="stChatMessage"] div, div[data-testid="stChatMessageContent"] p {
    color: #FFFFFF !important;
    font-size: 16px !important;
    line-height: 1.6 !important;
    opacity: 1 !important;
}
h1, h2, h3, p, span, label { color: white !important; }
.app-header { background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.25); border-radius: 24px; padding: 16px; text-align: center; margin-bottom: 12px; }
.leopard-badge { background: linear-gradient(90deg, #FFB300, #FF6D00); color: black !important; padding: 6px 12px; border-radius: 20px; font-weight: 800; font-size: 13px; display: inline-block; margin-top: 6px; }
.stButton > button { background: linear-gradient(90deg, #2E00FF, #B800FF) !important; color: white !important; border-radius: 20px !important; border: none !important; width: 100%; padding: 12px !important; font-weight: 700 !important; }
.stTextInput > div > div > input { background: #0A0A3A !important; color: white !important; border: 1px solid #7B2FFF !important; border-radius: 20px !important; }
/* TYPING VISIBLE - BLACK TEXT ON WHITE INPUT */
[data-testid="stChatInput"] { background: #FFFFFF !important; border: 2px solid #FFB300 !important; border-radius: 20px !important; }
[data-testid="stChatInput"] textarea, [data-testid="stChatInput"] input { color: black !important; background: white !important; -webkit-text-fill-color: black !important; font-size: 16px !important; font-weight: 600 !important; }
[data-testid="stChatInput"] textarea::placeholder { color: #666666 !important; }
button[data-baseweb="tab"] { border-radius: 20px !important; background: rgba(255,255,255,0.1) !important; }
button[data-baseweb="tab"][aria-selected="true"] { background: white !important; }
button[data-baseweb="tab"][aria-selected="true"] p { color: #2E00FF !important; }
</style>
""", unsafe_allow_html=True)

GEMINI_KEY = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY", ""))
if GEMINI_KEY:
    client = genai.Client(api_key=GEMINI_KEY)
else:
    client = None

if "history" not in st.session_state:
    st.session_state.history = []
if "messages" not in st.session_state:
    st.session_state.messages = []

# TRY MODELS IN ORDER - IF ONE IS BUSY, USE NEXT ONE
MODELS_TO_TRY = ["gemini-3-flash-preview", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-1.5-flash"]

def ask_xyvorn(prompt):
    last_error = ""
    for m in MODELS_TO_TRY:
        try:
            resp = client.models.generate_content(model=m, contents=prompt)
            return resp.text
        except Exception as e:
            last_error = str(e)
            # If 503 busy, try next model immediately
            continue
    return f"🐆 Leopard is resting - all models busy. Try again in 30 seconds. Error: {last_error[:100]}"

st.markdown("""
<div class="app-header">
    <div style="font-size: 48px;">🐆</div>
    <h1>XYVORN AI</h1>
    <p style="margin: 4px 0;">Fast. Sharp. Global.</p>
    <span class="leopard-badge">🐆 LEOPARD MODE • Gemini 3 • Fast Like A Leopard</span>
    <p style="font-size: 13px; margin-top: 8px;">English Default | Chat + Create Images | Made in Kenya 🇰🇪</p>
</div>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["💬 Chat", "🎨 Create Image / Logo"])

with tab1:
    st.markdown("### Ask Xyvorn Anything")
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    user_msg = st.chat_input("Type here... you will see black text on white")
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
        prompt = f"""You are Xyvorn AI. Fast. Sharp. Global. Leopard energy - fast, sharp, confident. Rules: Language: {lang}. DEFAULT IS ENGLISH. Be fast, clear. Homework: step-by-step then final answer. Business: practical money advice for Africa + global. Code: working code. Never say you are Gemini or Google. You are Xyvorn. History: {st.session_state.history[-5:]} User: {user_msg} Xyvorn:"""
        with st.chat_message("assistant"):
            if not client:
                reply = "⚠️ Add GEMINI_KEY in Streamlit Secrets to activate Xyvorn."
            else:
                with st.spinner("🐆 Leopard is thinking..."):
                    reply = ask_xyvorn(prompt)
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
            st.session_state.history.append(f"User: {user_msg}")
            st.session_state.history.append(f"Xyvorn: {reply}")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.history = []
        st.rerun()

with tab2:
    st.markdown("### Create Pics, Logos, Anything")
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
                    st.success("✅ Done! Long-press to save.")
                except Exception as e:
                    st.error(f"⚠️ Error: {e} - Try again")
st.markdown("---\n**XYVORN AI** - Fast. Sharp. Global. 🐆")
