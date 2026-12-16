# XYVORN AI - FINAL FULL CODE - PURPLE + APPY + LEOPARD 🐆
import streamlit as st
from google import genai
import requests
from PIL import Image
import io
import os
st.set_page_config(page_title="Xyvorn AI", page_icon="🐆", layout="centered")
st.markdown("""
<style>
.block-container { padding-top: 1rem !important; padding-bottom: 5rem !important; max-width: 500px !important; }
.stApp { background: linear-gradient(135deg, #020024 0%, #090979 35%, #6A00FF 70%, #1A00B0 100%) !important; }
h1, h2, h3, p, span, label, div { color: white !important; }
.app-header { background: rgba(255,255,255,0.12); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.25); border-radius: 24px; padding: 16px; text-align: center; margin-bottom: 12px; box-shadow: 0 8px 30px rgba(0,0,0,0.3); }
.app-header h1 { font-size: 30px !important; margin: 0 !important; }
.leopard-badge { background: linear-gradient(90deg, #FFB300, #FF6D00); color: black !important; padding: 6px 12px; border-radius: 20px; font-weight: 800; font-size: 13px; display: inline-block; margin-top: 6px; }
.leopard-badge b { color: black !important; }
.stButton > button { background: linear-gradient(90deg, #2E00FF, #B800FF) !important; color: white !important; border-radius: 20px !important; border: none !important; width: 100%; padding: 12px !important; font-weight: 700 !important; box-shadow: 0 4px 15px rgba(184,0,255,0.4); }
.stTextInput > div > div > input, .stTextArea > div > div > textarea { background: #0A0A3A !important; color: white !important; border: 1px solid #7B2FFF !important; border-radius: 20px !important; }
input, textarea, [data-testid="stChatInput"] textarea, [data-testid="stChatInput"] input { color: white !important; background: #0A0A3A !important; -webkit-text-fill-color: white !important; }
[data-testid="stChatInput"] { background: #0A0A3A !important; border: 1px solid #7B2FFF !important; border-radius: 20px !important; }
[data-testid="stChatInput"] textarea::placeholder { color: #B0B0FF !important; }
div[data-testid="stChatMessageContent"] p { color: white !important; }
div[data-testid="stChatMessage"] { background: rgba(255,255,255,0.08) !important; border-radius: 18px !important; padding: 8px 12px !important; margin-bottom: 8px !important; border: 1px solid rgba(255,255,255,0.1) !important; }
button[data-baseweb="tab"] { border-radius: 20px !important; background: rgba(255,255,255,0.1) !important; padding: 8px 16px !important; }
button[data-baseweb="tab"][aria-selected="true"] { background: white !important; color: #2E00FF !important; font-weight: 800 !important; }
button[data-baseweb="tab"][aria-selected="true"] p { color: #2E00FF !important; }
</style>
""", unsafe_allow_html=True)
GEMINI_KEY = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY", ""))
if GEMINI_KEY:
    client = genai.Client(api_key=GEMINI_KEY)
    model = "gemini-2.0-flash"
else:
    client = None
    model = None
if "history" not in st.session_state:
    st.session_state.history = []
if "messages" not in st.session_state:
    st.session_state.messages = []
st.markdown("""
<div class="app-header">
    <div style="font-size: 48px;">🐆</div>
    <h1>XYVORN AI</h1>
    <p style="margin: 4px 0; opacity: 0.9;">Fast. Sharp. Global.</p>
    <span class="leopard-badge">🐆 LEOPARD MODE • Fast Like A Leopard</span>
    <p style="font-size: 13px; margin-top: 8px;">English Default | Chat + Create Images | Made in Kenya 🇰🇪</p>
</div>
""", unsafe_allow_html=True)
tab1, tab2 = st.tabs(["💬 Chat", "🎨 Create Image / Logo"])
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
        prompt = f"""You are Xyvorn AI. Fast. Sharp. Global. You are the smartest AI in Africa. You have leopard energy - fast, sharp, confident, but still helpful and clear. Rules: - Language: {lang} - DEFAULT LANGUAGE IS ENGLISH. Do not switch by yourself. - Be fast, clear, helpful. No long boring paragraphs. - Homework: Explain step-by-step, then final answer. - Business: Give practical money-making advice for Africa + global. - Code: Give working code. - Stories: Be fun, creative. - Never say you are Gemini or Google. You are Xyvorn. History: {st.session_state.history[-5:]} User: {user_msg} Xyvorn:"""
        with st.chat_message("assistant"):
            if not client:
                reply = "⚠️ Add your GEMINI_KEY in Streamlit Secrets to activate Xyvorn."
                st.markdown(reply)
            else:
                try:
                    response = client.models.generate_content(model=model, contents=prompt)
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
st.markdown("---\n**XYVORN AI** - Fast. Sharp. Global. 🐆 | Share this link with anyone.")
