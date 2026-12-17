# XYVORN AI - CLEAN - WITH LOGO.PNG
import streamlit as st
from google import genai
import os
from google.genai import types

st.set_page_config(page_title="Xyvorn AI", page_icon="logo.png", layout="wide")

st.markdown("""<style>
.stApp{background:#212121!important}
.block-container{max-width:760px!important;padding-top:1rem!important;padding-bottom:7rem!important}
header{visibility:hidden}
section[data-testid="stSidebar"]{background:#171717!important;border-right:1px solid #2f2f2f!important}
section[data-testid="stSidebar"] *{color:#fff!important}
div[data-testid="stChatMessage"]{background:transparent!important;border:none!important;padding:12px 0!important}
div[data-testid="stChatMessage"] p, div[data-testid="stChatMessage"] li, div[data-testid="stChatMessage"] span{color:#ECECEC!important;font-size:16px!important;line-height:1.6!important}
div[data-testid="stChatMessageAvatar"]{background:transparent!important}
code,pre{color:#000!important;background:#FFD54F!important;border-radius:8px!important}
.top-bar{position:fixed;top:0;left:0;right:0;z-index:999;background:#212121;padding:10px 16px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #2f2f2f}
.logo-text{font-weight:800;font-size:18px;color:#fff}
.badge{background:#FFB300;color:#000;padding:3px 10px;border-radius:20px;font-size:12px;font-weight:800}
.stButton>button{background:#2f2f2f!important;color:#fff!important;border:1px solid #444!important;border-radius:12px!important}
.stButton>button:hover{background:#3f3f3f!important}
[data-testid="stChatInput"]{background:#2f2f2f!important;border:1px solid #444!important;border-radius:24px!important}
[data-testid="stChatInput"] textarea{color:#fff!important;background:transparent!important;-webkit-text-fill-color:#fff!important;font-size:16px!important}
[data-testid="stChatInput"] textarea::placeholder{color:#999!important}
</style>""", unsafe_allow_html=True)

@st.cache_resource
def get_client():
    k = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY",""))
    return genai.Client(api_key=k) if k else None
client = get_client()

if "messages" not in st.session_state: st.session_state.messages=[]
if "mode" not in st.session_state: st.session_state.mode="⚡ Short"
if "chats" not in st.session_state: st.session_state.chats=[]

TURBO = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]
LOGO = "logo.png" if os.path.exists("logo.png") else None

# --- SIDEBAR ---
with st.sidebar:
    if LOGO:
        st.image(LOGO, width=70)
    else:
        st.markdown("### 🐆")
    st.markdown("### Xyvorn AI")
    if st.button("＋ New Chat", use_container_width=True):
        if st.session_state.messages:
            st.session_state.chats.append(st.session_state.messages[0]["content"][:30])
        st.session_state.messages=[]; st.rerun()
    st.markdown("---")
    st.markdown("**Recent Chats**")
    if not st.session_state.chats:
        st.caption("No chats yet")
    for c in st.session_state.chats[-8:]:
        st.caption(f"💬 {c}")
    st.markdown("---")
    st.markdown("**Model**")
    mode = st.radio("Choose:", ["⚡ Short - Fast", "📖 Long - Detailed"], index=0 if "Short" in st.session_state.mode else 1)
    st.session_state.mode = mode
    st.markdown("---")
    st.markdown("**About**")
    st.caption("Fast. Sharp. Global.")
    if LOGO:
        st.image(LOGO, width=40)
    if st.button("Clear All 🧹", use_container_width=True):
        st.session_state.messages=[]; st.session_state.chats=[]; st.rerun()

# --- TOP BAR ---
if LOGO:
    st.markdown("""<div class="top-bar"><div style="display:flex;align-items:center;gap:8px;"><img src="logo.png" width="28" style="border-radius:50%;"><span class="logo-text">Xyvorn AI ▾</span></div><div><span class="badge">⚡ CRAZY FAST</span></div></div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="top-bar"><div class="logo-text">🐆 Xyvorn AI ▾</div><div><span class="badge">⚡ CRAZY FAST</span></div></div>""", unsafe_allow_html=True)
st.markdown("<div style='height:50px;'></div>", unsafe_allow_html=True)

# --- WELCOME ---
if not st.session_state.messages:
    if LOGO:
        col1, col2, col3 = st.columns([1,1,1])
        with col2:
            st.image(LOGO, width=110)
    else:
        st.markdown("<h1 style='text-align:center;font-size:50px;'>🐆</h1>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align:center;font-size:32px;color:#fff;margin-top:10px;'>What can I help with?</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#999;'>I'm Xyvorn AI - Fast. Sharp. Global.</p>", unsafe_allow_html=True)
    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    with c1:
        if st.button("📚 Homework\nHelp me study", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Help me study"}); st.rerun()
    with c2:
        if st.button("💼 Business\nGive me ideas", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Give me business ideas"}); st.rerun()
    with c3:
        if st.button("💻 Code\nWrite code", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Write code for me"}); st.rerun()
    with c4:
        if st.button("✍️ Story\nWrite a story", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Write a story"}); st.rerun()
    st.markdown("<div style='height:30px;'></div>", unsafe_allow_html=True)

# --- CHAT HISTORY ---
for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar=LOGO if m["role"]=="assistant" and LOGO else "🐆" if m["role"]=="assistant" else "👤"):
        st.markdown(m["content"])

# --- INPUT ---
q = st.chat_input("Message Xyvorn...")

if q:
    st.session_state.messages.append({"role":"user","content":q})
    with st.chat_message("user", avatar="👤"): st.markdown(q)
    tl=q.lower()
    lang="Swahili ONLY" if any(w in tl for w in ["habari","mambo","asante","karibu","sawa","nini","vipi","poa"]) else "French ONLY" if any(w in tl for w in ["bonjour","merci"]) else "Spanish ONLY" if any(w in tl for w in ["hola","gracias"]) else "English ONLY"
    if any(w in tl for w in ["who are you","what are you","your name","who made you","who created you","are you gemini","are you google"]):
        ans="I'm Xyvorn AI - Fast. Sharp. Global." if "Short" in st.session_state.mode else "I'm Xyvorn AI - Fast. Sharp. Global.\n\nI'm the smartest AI, built for homework, business, code, stories and creating images. Fast like a leopard, sharp like a claw."
        with st.chat_message("assistant", avatar=LOGO if LOGO else "🐆"): st.markdown(ans)
        st.session_state.messages.append({"role":"assistant","content":ans}); st.rerun()
    if "Short" in st.session_state.mode:
        prompt=f"YOU ARE XYVORN AI, NOT GEMINI, NOT GOOGLE. Never say Gemini/Google. Lang: {lang}. Answer SUPER SHORT: max 3 lines, sharp, direct. Q: {q}"
        max_tokens=350
    else:
        prompt=f"YOU ARE XYVORN AI, NOT GEMINI, NOT GOOGLE. Never say Gemini/Google. Lang: {lang}. Answer LONG and FULL: step-by-step, examples, headings. Q: {q}"
        max_tokens=1800
    cfg=types.GenerateContentConfig(max_output_tokens=max_tokens, temperature=0.3)
    with st.chat_message("assistant", avatar=LOGO if LOGO else "🐆"):
        if not client:
            ans="⚠️ Add GEMINI_KEY in Secrets."; st.markdown(ans)
        else:
            ph=st.empty(); full=""; err=""
            for model in TURBO:
                try:
                    resp=client.models.generate_content(model=model, contents=prompt, config=cfg)
                    full=(resp.text or "").strip()
                    if not full: continue
                    full=full.replace("Gemini","Xyvorn AI").replace("Google","Xyvorn")
                    ph.markdown(full); break
                except Exception as e: err=str(e); continue
            if not full:
                full=f"🐆 Try again in 5 sec. {err[:120]}"; ph.markdown(full)
            ans=full
        st.session_state.messages.append({"role":"assistant","content":ans})

st.markdown("<p style='text-align:center;color:#777;font-size:12px;margin-top:20px;'>Xyvorn AI can make mistakes. Check important info.</p>", unsafe_allow_html=True)
