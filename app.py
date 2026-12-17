,# XYVORN AI - 100% ORIGINAL - REAL SOURCES FOR EVERYTHING
import streamlit as st
from google import genai
import os
import base64
import requests
import xml.etree.ElementTree as ET
import urllib.parse
from datetime import datetime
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
.block-container{max-width:760px!important;padding-top:2.5rem!important;padding-bottom:120px!important}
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
.live-badge{background:#00C853;color:#fff;padding:2px 8px;border-radius:10px;font-size:11px;font-weight:800}
</style>""", unsafe_allow_html=True)

@st.cache_resource
def get_client():
    k = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY",""))
    return genai.Client(api_key=k) if k else None
client = get_client()

@st.cache_resource
def get_working_models(_client):
    try:
        all_models = list(_client.models.list())
        found = []
        for m in all_models:
            name = m.name.replace("models/", "")
            if "flash" in name.lower() and "image" not in name.lower() and "tts" not in name.lower() and "embed" not in name.lower():
                found.append(name)
        found = sorted(found, reverse=True)
        if found: return found
    except: pass
    return ["gemini-2.5-flash", "gemini-2.5-flash-lite"]

# ========== ORIGINAL SOURCES - REAL DATA, NOT AI MEMORY ==========

def get_wikipedia(query):
    """Real original info from Wikipedia"""
    try:
        # Search Wikipedia
        s_url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(query)}&format=json&srlimit=3"
        r = requests.get(s_url, timeout=8, headers={"User-Agent":"XyvornAI/1.0"})
        results = r.json()["query"]["search"]
        if not results: return "", []
        out = ""
        links = []
        for res in results[:2]:
            title = res["title"]
            page_url = f"https://en.wikipedia.org/w/api.php?action=query&prop=extracts&exintro&explaintext&titles={urllib.parse.quote(title)}&format=json"
            pr = requests.get(page_url, timeout=8, headers={"User-Agent":"XyvornAI/1.0"})
            pages = pr.json()["query"]["pages"]
            for pid, page in pages.items():
                extract = page.get("extract","")[:1500]
                if extract:
                    out += f"\n[Wikipedia - {title}]:\n{extract}\n"
                    links.append(f"https://en.wikipedia.org/wiki/{urllib.parse.quote(title)}")
        return out, links
    except:
        return "", []

def get_duckduckgo(query):
    """Real web search results from DuckDuckGo - original web sources"""
    try:
        url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
        r = requests.get(url, timeout=8, headers={"User-Agent":"Mozilla/5.0"})
        # Simple parse - get titles and snippets
        text = r.text
        # We use the instant answer API instead - cleaner
        api = f"https://api.duckduckgo.com/?q={urllib.parse.quote(query)}&format=json&no_html=1&skip_disambig=1"
        r2 = requests.get(api, timeout=8)
        data = r2.json()
        out = ""
        links = []
        if data.get("AbstractText"):
            out += f"\n[Web - {data.get('AbstractSource','')}]:\n{data.get('AbstractText')}\n"
            if data.get("AbstractURL"): links.append(data.get("AbstractURL"))
        for topic in data.get("RelatedTopics", [])[:3]:
            if isinstance(topic, dict) and "Text" in topic:
                out += f"\n[Web]: {topic['Text'][:400]}\n"
                if "FirstURL" in topic: links.append(topic["FirstURL"])
        return out, links
    except:
        return "", []

def get_premier_league_table():
    try:
        url = "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/standings"
        r = requests.get(url, timeout=10, headers={"User-Agent":"Mozilla/5.0"})
        data = r.json()
        entries = data["children"][0]["standings"]["entries"]
        out = "### ⚽ Premier League Table - LIVE\n\n"
        out += f"Updated: {datetime.now().strftime('%d %b %Y, %H:%M')}\n\n"
        out += "| Pos | Team | P | W | D | L | GF | GA | GD | Pts |\n|---|---|---|---|---|---|---|---|---|---|\n"
        for e in entries:
            t = e["team"]; s = e["stats"]
            d = {x["name"]: x["value"] for x in s}
            out += f"| {d.get('rank','')} | {t.get('displayName','')} | {d.get('gamesPlayed','')} | {d.get('wins','')} | {d.get('ties','')} | {d.get('losses','')} | {d.get('pointsFor','')} | {d.get('pointsAgainst','')} | {d.get('pointDifferential','')} | {d.get('points','')} |\n"
        out += "\n<span class='live-badge'>● LIVE DATA - ESPN</span> - Real standings, not AI guess."
        return out
    except: return None

def get_live_scores():
    try:
        url = "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard"
        r = requests.get(url, timeout=10, headers={"User-Agent":"Mozilla/5.0"})
        data = r.json()
        out = "### ⚽ Premier League - Live Scores & Results\n\n"
        if not data.get("events"): return "No matches today. Check fixtures."
        for ev in data["events"][:15]:
            comp = ev["competitions"][0]
            home = comp["competitors"][0]; away = comp["competitors"][1]
            status = comp.get("status", {}).get("type", {}).get("description", "")
            out += f"**{home['team']['displayName']} {home.get('score','-')} - {away.get('score','-')} {away['team']['displayName']}** - {status}\n\n"
        out += "\n<span class='live-badge'>● LIVE DATA - ESPN</span>"
        return out
    except: return None

def get_live_news():
    try:
        url = "https://feeds.bbci.co.uk/news/world/rss.xml"
        r = requests.get(url, timeout=10, headers={"User-Agent":"Mozilla/5.0"})
        root = ET.fromstring(r.content)
        out = "### 📰 Latest News - LIVE from BBC\n\n"
        for item in root.findall(".//item")[:10]:
            title = item.find("title").text if item.find("title") is not None else ""
            desc = item.find("description").text if item.find("description") is not None else ""
            link = item.find("link").text if item.find("link") is not None else ""
            pub = item.find("pubDate").text if item.find("pubDate") is not None else ""
            out += f"**[{title}]({link})**\n{desc[:250]}...\n*{pub}*\n\n---\n\n"
        out += "\n<span class='live-badge'>● LIVE DATA - BBC NEWS</span> - Real original news."
        return out
    except: return None

if "messages" not in st.session_state: st.session_state.messages=[]
if "mode" not in st.session_state: st.session_state.mode="📖 Long - Detailed"
if "chats" not in st.session_state: st.session_state.chats=[]

TURBO = get_working_models(client) if client else ["gemini-2.5-flash"]

with st.sidebar:
    if LOGO: st.image(LOGO, width=80)
    st.markdown("### Xyvorn AI")
    st.caption(f"Model: {TURBO[0] if TURBO else '...'}")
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
    st.caption("Fast. Sharp. Global. ● Original Sources")
    if st.button("Clear All 🧹", use_container_width=True):
        st.session_state.messages=[]; st.session_state.chats=[]; st.rerun()

if LOGO_B64:
    st.markdown(f"""<div class="top-bar"><div style="display:flex;align-items:center;gap:8px;"><img src="data:image/jpeg;base64,{LOGO_B64}" width="32" style="border-radius:8px;"><span class="logo-text">Xyvorn AI ▾</span></div><div><span class="badge">● ORIGINAL</span></div></div>""", unsafe_allow_html=True)
else:
    st.markdown("""<div class="top-bar"><div class="logo-text">Xyvorn AI ▾</div><div><span class="badge">● ORIGINAL</span></div></div>""", unsafe_allow_html=True)

if not st.session_state.messages:
    if LOGO:
        cL,cC,cR = st.columns([1,1.2,1])
        with cC: st.image(LOGO, width=160)
    st.markdown("<h1 style='text-align:center;font-size:28px;color:#fff;margin-top:5px;'>What can I help with?</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#A78BFA;font-size:14px;'>I'm Xyvorn AI - Fast. Sharp. Global.</p>", unsafe_allow_html=True)
    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    r1c1, r1c2 = st.columns(2)
    r2c1, r2c2 = st.columns(2)
    with r1c1:
        if st.button("⚽ Premier League\nLive Table", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Premier League table"}); st.rerun()
    with r1c2:
        if st.button("📰 Latest News\nLive", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Latest news today"}); st.rerun()
    with r2c1:
        if st.button("💻 Code\nWrite code", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Write code for me"}); st.rerun()
    with r2c2:
        if st.button("✍️ Story\nWrite a story", use_container_width=True):
            st.session_state.messages.append({"role":"user","content":"Write a story"}); st.rerun()

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar="🐆" if m["role"]=="assistant" else "👤"):
        st.markdown(m["content"], unsafe_allow_html=True)

q = st.chat_input("Message Xyvorn...")

if q:
    st.session_state.messages.append({"role":"user","content":q})
    with st.chat_message("user", avatar="👤"): st.markdown(q)
    tl=q.lower().strip()
    lang="Swahili ONLY" if any(w in tl for w in ["habari","mambo","asante","karibu","sawa","nini","vipi","poa"]) else "French ONLY" if any(w in tl for w in ["bonjour","merci"]) else "Spanish ONLY" if any(w in tl for w in ["hola","gracias"]) else "English ONLY"

    if tl in ["hi","hello","hey","hii","habari","mambo","yo","sasa"]:
        ans="Hi! 👋 I'm Xyvorn AI - Fast. Sharp. Global.\n\nWhat can I help you with today? Ask me anything - homework, news, scores, tables, code, stories."
        with st.chat_message("assistant", avatar="🐆"): st.markdown(ans)
        st.session_state.messages.append({"role":"assistant","content":ans}); st.rerun()

    if any(w in tl for w in ["who are you","what are you","your name","who made you","who created you","are you gemini","are you google"]):
        ans="I'm Xyvorn AI - Fast. Sharp. Global.\n\nI give you full, complete answers - homework, business, code, stories, news, scores, tables and more."
        with st.chat_message("assistant", avatar="🐆"): st.markdown(ans)
        st.session_state.messages.append({"role":"assistant","content":ans}); st.rerun()

    # ===== LIVE DATA FIRST =====
    real_answer = None
    if any(w in tl for w in ["premier league table","league table","standings","epl table"]):
        real_answer = get_premier_league_table()
    elif any(w in tl for w in ["live score","scores today","today match","results"]):
        real_answer = get_live_scores()
    elif any(w in tl for w in ["latest news","news today","breaking news","what is happening"]):
        real_answer = get_live_news()

    if real_answer:
        with st.chat_message("assistant", avatar="🐆"):
            st.markdown(real_answer, unsafe_allow_html=True)
        st.session_state.messages.append({"role":"assistant","content":real_answer})
        st.rerun()

    # ===== ORIGINAL SOURCES FOR EVERYTHING ELSE =====
    is_long = "Long" in st.session_state.mode
    is_creative = any(w in tl for w in ["write a story","write code","make a poem","joke","idea","homework help","explain"])

    with st.chat_message("assistant", avatar="🐆"):
        ph = st.empty()
        ph.markdown("""<div class="thinking">🔍 Xyvorn is checking original sources...</div>""", unsafe_allow_html=True)

        # For creative stuff, AI is original by nature - no need to search
        real_sources = ""
        source_links = []
        if not is_creative:
            wiki_text, wiki_links = get_wikipedia(q)
            web_text, web_links = get_duckduckgo(q)
            real_sources = wiki_text + "\n" + web_text
            source_links = wiki_links + web_links

        if is_long:
            if real_sources:
                prompt=f"""YOU ARE XYVORN AI. Lang: {lang}
                You MUST answer ONLY using the REAL ORIGINAL SOURCES below. Do NOT invent facts. Do NOT use your memory if it conflicts with sources.
                If sources do not contain the answer, say 'I could not find original info on this' and give only what sources say.
                REAL ORIGINAL SOURCES:
                {real_sources[:4000]}
                RULES:
                - Give FULL, COMPLETE info in tables, headings, bullets.
                - Premier League = ALL 20 teams if asked.
                - Be detailed, accurate, original.
                Q: {q}"""
            else:
                prompt=f"""YOU ARE XYVORN AI. Lang: {lang}. Give FULL, COMPLETE info. Use headings, tables, bullets. If unsure, say you are not sure - do not guess. Q: {q}"""
            max_tokens=4000
        else:
            if real_sources:
                prompt=f"""YOU ARE XYVORN AI. Lang: {lang}. Answer SHORT but COMPLETE using ONLY these REAL SOURCES: {real_sources[:2000]}. Do not invent. Q: {q}"""
            else:
                prompt=f"""YOU ARE XYVORN AI. Lang: {lang}. Answer SHORT but COMPLETE. Q: {q}"""
            max_tokens=800

        cfg = types.GenerateContentConfig(max_output_tokens=max_tokens, temperature=0.1)
        if not client:
            ans="⚠️ Add GEMINI_KEY in Secrets."; ph.markdown(ans)
        else:
            full=""; last_err=""
            for model in TURBO:
                try:
                    resp=client.models.generate_content(model=model, contents=prompt, config=cfg)
                    full=(resp.text or "").strip()
                    if not full: continue
                    full=full.replace("Gemini","Xyvorn AI").replace("Google","Xyvorn")
                    # Add original sources
                    if source_links:
                        full += "\n\n**Original Sources:**\n" + "\n".join([f"- {l}" for l in list(set(source_links))[:5]])
                    else:
                        full += "\n\n*Original answer by Xyvorn AI*"
                    ph.markdown(full); break
                except Exception as e:
                    last_err=str(e); continue
            if not full:
                full=f"🐆 Still having trouble. Error: {last_err[:200]}"; ph.markdown(full)
            ans=full
        st.session_state.messages.append({"role":"assistant","content":ans})

st.markdown("<p style='text-align:center;color:#777;font-size:11px;margin-top:10px;'>Xyvorn AI can make mistakes. Check important info.</p>", unsafe_allow_html=True)
