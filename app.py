# XYVORN AI - GOOGLE SEARCH MODE - FULL INFO
import streamlit as st
from google import genai
import os
import base64
from google.genai import types

st.set_page_config(page_title="Xyvorn AI", page_icon="🐆", layout="centered")

def find_logo():
    for name in ["logo.png", "logo.jpg", "logo.jpeg", "logo.webp", "logo.PNG", "logo.JPG"]:
        if os.path.exists(name):
            return name
    return None
LOGO = find_logo()
def get_logo_base64():
    if LOGO:
        with open(LOGO, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None
LOGO_B64 = get_logo_base64()

st.markdown("""<style>
header{visibility:hidden!important}
footer{visibility:hidden!important}
[data-testid="stDecoration"]{display:none!important}
[data-testid="stToolbar"]{display:none!important}
.stApp{background:#0A0A2E!important}
.block-container{max-width:760px!important;padding-top:0.5rem!important;padding-bottom:120px!important}
section[data-testid="stSidebar"]{background:#0A0A2E!important}
section[data-testid="stSidebar"] *{color:#fff!important}
div[data-testid="stChatMessage"]{background:transparent!important;border:none!important;padding:10px 0!important}
div[data-testid="stChatMessage"] p, div[data-testid="stChatMessage"] li{color:#ECECEC!important;font-size:16px!important;line-height:1.6!important}
div[data-testid="stChatMessageAvatar"]{background:#7B2FFF!important}
code,pre{color:#000!important;background:#FFD54F!important;border-radius:8px!important}
table{color:#fff!important;background:#1A1A4A!important;width:100%!important}
th,td{color:#fff!important;border:1px solid #444!important;padding:8px!important;font-size:13px!important}
.top-bar{background:#0A0A2E;padding:10px 4px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #2f2f2f;margin-bottom:10px}
.logo-text{font-weight:800;font-size:18px;color:#fff}
.badge{background:#7B2FFF;color:#fff;padding:4px 12px;border-radius:20px;font-size:11px;font-weight:800}
.stButton>button{background:#1A1A4A!important;color:#fff!important;border:1px solid #444!important;border-radius:14px!important;padding:12px 6px!important;font-size:14px!important;white-space:pre-line!important;height:auto!important;min-height:52px!important}
.stButton>button:hover{background:#2A2A6A!important;border-color:#7B2FFF!important}
[data-testid="stChatInput"]{background:#1A1A4A!important;border:1px solid #555!important;border-radius:24px!important;box-shadow:none!important}
[data-testid="stChatInput"] > div{background:#1A1A4A!important}
[data-testid="stChatInput"] div{background:#1A1A4A!important}
[data-testid="stChatInput"] textarea{color:#FFFFFF!important;background:#1A1A4A!important;-webkit-text-fill-color:#FFFFFF!important;caret-color:#FFFFFF!important;opacity:1!important;font-size:16px!important}
[data-testid="stChatInput"] textarea::placeholder{color:#AAAAAA!important;-webkit-text-fill-color:#AAAAAA!important;opacity:1!important}
[data-testid="stChatInput"] button{color:#7B2FFF!important;background:#1A1A4A!important}
[data-testid="stBottom"]{background:#0A0A2E!important}
[data-testid="stBottom"] > div{background:#0A0A2E!important}
[data-testid="stBottom"] div{background:#0A0A2E!important}
.thinking{color:#A78BFA!important;font-size:15px!important;font-weight:600!important}
</style>""", unsafe_allow_html=True)

@st.cache_resource
def get_client():
    k = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY",""))
    return genai.Client(api_key=k) if k else None
client = get_client()

if "messages" not in st.session_state: st.session_state.messages=[]
if "mode" not in st.session_state: st.session_state.mode="📖 Long - Detailed"
if "chats" not in st.session_state: st.session_state.chats=[]

# Use models that support Google Search
TURBO = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-2.5-flash", "gemini-2.0-flash"]

with st.sidebar:
    if LOGO: st.image(LOGO, width=80)
    st.markdown("### Xyvorn AI")
    if st.button("＋ New Chat", use_container_width=True):
        if st.session_state.messages: st.session_state.chats.append(st.session_state.messages[0]["content"][:30])
        st.session_state.messages=[]; st.rerun()
    st.markdown("---")
    st.markdown("**Recent Chats**")
    if not st.session_state.chats: st.caption("No chats yet")
    for c in st.session_state.chats[-8:]: st.caption(f"💬 {c}")
    st.markdown("---")
    st.markdown("**Model**")
    mode = st.radio("Choose:", ["⚡ Short - Fast", "📖 Long - Detailed"], index=1 if "Long" in st.session_state.mode else 0)
    st.session_state.mode = mode
    st.markdown("---")
    st.caption("Fast. Sharp. Global. 🔍 Search ON")
    if st.button("Clear All 🧹", use_container_width=True):
        st.session_state.messages=[]; st.session_state.chats=[]; st.rerun()

if LOGO_B64:
    st.markdown(f"""<div class="top-bar"><div style="display:flex;align-items:center;gap:8px;"><img src="data:image/jpeg;base64,{LOGO_B64}" width="32" style="border-radius:8px;"><span class="logo-text">Xyvorn AI ▾</span></div><div><span class="badge">🔍 SEARCH ON</span></div></div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="top-bar"><div class="logo-text">Xyvorn AI ▾</div><div><span class="badge">🔍 SEARCH ON</span></div></div>""", unsafe_allow_html=True)

if not st.session_state.messages:
    if LOGO:
        cL,cC,cR = st.columns([1,1.2,1])
        with cC: st.image(LOGO, width=160)
    st.markdown("<h1 style='text-align:center;font-size:28px;color:#fff;margin-top:5px;'>What can I help with?</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#A78BFA;font-size:14px;'>I'm Xyvorn AI - I search like Google, answer like Xyvorn.</p>", unsafe_allow_html=True)
    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    r1c1, r1c2 = st.columns(2)
    r2c1, r2c2 = st.columns(2)
    with r1c1:
        if st.button("⚽ Premier League\nFull table", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Premier League table full - all 20 teams with points"}); st.rerun()
    with r1c2:
        if st.button("📰 Latest News\nWhat is happening today?", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Latest news today - full details"}); st.rerun()
    with r2c1:
        if st.button("💻 Code\nWrite code", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Write code for me"}); st.rerun()
    with r2c2:
        if st.button("✍️ Story\nWrite a story", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Write a story"}); st.rerun()

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar="🐆" if m["role"]=="assistant" else "👤"):
        st.markdown(m["content"])

q = st.chat_input("Search anything... like Google")

if q:
    st.session_state.messages.append({"role":"user","content":q})
    with st.chat_message("user", avatar="👤"): st.markdown(q)
    tl=q.lower()
    lang="Swahili ONLY" if any(w in tl for w in ["habari","mambo","asante","karibu","sawa","nini","vipi","poa"]) else "French ONLY" if any(w in tl for w in ["bonjour","merci"]) else "Spanish ONLY" if any(w in tl for w in ["hola","gracias"]) else "English ONLY"
    if any(w in tl for w in ["who are you","what are you","your name","who made you","who created you","are you gemini","are you google"]):
        ans="I'm Xyvorn AI - Fast. Sharp. Global." if "Short" in st.session_state.mode else "I'm Xyvorn AI - Fast. Sharp. Global.\n\nI search the web like Google and give you full, complete answers - homework, business, code, stories, news, scores, tables and more."
        with st.chat_message("assistant", avatar="🐆"): st.markdown(ans)
        st.session_state.messages.append({"role":"assistant","content":ans}); st.rerun()

    # --- GOOGLE SEARCH MODE ---
    is_long = "Long" in st.session_state.mode
    if is_long:
        prompt=f"""YOU ARE XYVORN AI, a search engine like Google. Use Google Search to get LATEST, REAL, UP-TO-DATE info. Never guess old data.
        Lang: {lang}
        RULES:
        - SEARCH THE WEB FIRST for any factual question: tables, scores, news, prices, teams, people, events.
        - ALWAYS give FULL, COMPLETE info like Google - never Top 4 only, never summary only.
        - Premier League table = ALL 20 teams in markdown TABLE: Pos | Team | P | W | D | L | GF | GA | GD | Pts
        - News = headline + full details + date + what happened
        - Scores = ALL matches, not just 2-3
        - Use headings, tables, bullet points. Be detailed.
        - At the end, add Sources if available.
        Q: {q}"""
        max_tokens=5000
    else:
        prompt=f"""YOU ARE XYVORN AI. Use Google Search for latest info. Lang: {lang}. Answer SHORT but COMPLETE and UP-TO-DATE. Use search for facts. Q: {q}"""
        max_tokens=1000

    # Google Search Tool - this makes it search like Google
    try:
        search_tool = types.Tool(google_search=types.GoogleSearch())
        cfg = types.GenerateContentConfig(max_output_tokens=max_tokens, temperature=0.2, tools=[search_tool])
    except:
        cfg = types.GenerateContentConfig(max_output_tokens=max_tokens, temperature=0.2)

    with st.chat_message("assistant", avatar="🐆"):
        ph = st.empty()
        ph.markdown("""<div class="thinking">🔍 Xyvorn is searching...</div>""", unsafe_allow_html=True)
        if not client:
            ans="⚠️ Add GEMINI_KEY in Secrets."; ph.markdown(ans)
        else:
            full=""; err=""; sources_text=""
            for model in TURBO:
                try:
                    resp=client.models.generate_content(model=model, contents=prompt, config=cfg)
                    full=(resp.text or "").strip()
                    if not full: continue
                    full=full.replace("Gemini","Xyvorn AI").replace("Google","Xyvorn")
                    # Try to get sources from grounding
                    try:
                        cands = resp.candidates[0].grounding_metadata.grounding_chunks if resp.candidates else []
                        if cands:
                            links=[]
                            for ch in cands:
                                if hasattr(ch, 'web') and ch.web:
                                    links.append(f"- [{ch.web.title}]({ch.web.uri})")
                            if links:
                                sources_text="\n\n**Sources:**\n" + "\n".join(links[:5])
                    except:
                        pass
                    ph.markdown(full + sources_text); break
                except Exception as e:
                    err=str(e)
                    ph.markdown("""<div class="thinking">🔍 Xyvorn is searching...</div>""", unsafe_allow_html=True)
                    continue
            if not full:
                full=f"🐆 Try again in 5 sec. {err[:150]}"; ph.markdown(full)
            ans=full + sources_text
        st.session_state.messages.append({"role":"assistant","content":ans})

st.markdown("<p style='text-align:center;color:#777;font-size:11px;margin-top:10px;'>Xyvorn AI can make mistakes. Check important info.</p>", unsafe_allow_html=True)
