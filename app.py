# XYVORN AI - ULTIMATE FINAL - CRAZY FAST + ALL FIXES 🔥🐆⚡⚽
import streamlit as st
from google import genai
import requests
from PIL import Image
import io, os
import streamlit.components.v1 as components
from google.genai import types

st.set_page_config(page_title="Xyvorn AI", page_icon="🐆", layout="centered")

# --- STYLE: PURPLE + APPY + LEOPARD + VISIBLE ---
st.markdown("""<style>.block-container{padding-top:0.3rem!important;padding-bottom:3rem!important;max-width:520px!important}.stApp{background:linear-gradient(135deg,#020024,#090979 35%,#6A00FF 70%,#1A00B0)!important}div[data-testid="stChatMessage"]{background:#000!important;border:2px solid #FFB300!important;border-radius:18px!important;padding:10px!important;margin-bottom:8px!important}div[data-testid="stChatMessage"] p,div[data-testid="stChatMessage"] li,div[data-testid="stChatMessage"] span{color:#fff!important;font-size:16px!important;line-height:1.5!important}h1,h2,h3,p,span,label{color:#fff!important}code,pre{color:#000!important;background:#FFD54F!important;border-radius:8px!important}.app-header{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:24px;padding:12px;text-align:center;margin-bottom:10px}.leopard-badge{background:linear-gradient(90deg,#FFB300,#FF6D00);color:#000!important;padding:5px 12px;border-radius:20px;font-weight:800;font-size:13px}.stButton>button{background:linear-gradient(90deg,#2E00FF,#B800FF)!important;color:#fff!important;border-radius:20px!important;border:none!important;width:100%;padding:10px!important;font-weight:700!important}[data-testid="stChatInput"]{background:#fff!important;border:2px solid #FFB300!important;border-radius:20px!important}[data-testid="stChatInput"] textarea{color:#000!important;background:#fff!important;-webkit-text-fill-color:#000!important;font-size:16px!important;font-weight:600!important}[data-testid="stChatInput"] textarea::placeholder{color:#666!important}button[data-baseweb="tab"]{border-radius:20px!important;background:rgba(255,255,255,.1)!important}button[data-baseweb="tab"][aria-selected="true"]{background:#fff!important}button[data-baseweb="tab"][aria-selected="true"] p{color:#2E00FF!important}</style>""", unsafe_allow_html=True)

@st.cache_resource
def get_client():
    k = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY",""))
    return genai.Client(api_key=k) if k else None
client = get_client()
if "messages" not in st.session_state: st.session_state.messages=[]
if "mode" not in st.session_state: st.session_state.mode="⚡ Short"

# GEMINI 3.8 ONLY - NO DEAD MODELS
TURBO = ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]

st.markdown("""<div class="app-header"><div style="font-size:42px;">🐆🔥</div><h1 style="margin:0;">XYVORN AI</h1><p style="margin:2px 0;">Fast. Sharp. Global.</p><span class="leopard-badge">🔥 SUPER CRAZY FAST • Gemini 3.8 • Leopard Mode</span><p style="font-size:12px;margin-top:6px;">English Default | Chat + Images + Game | Made in Kenya 🇰🇪</p></div>""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["💬 Chat 🔥", "🎨 Image", "⚽ Game"])

# --- TAB 1: CRAZY FAST CHAT + SHORT/LONG + IDENTITY LOCK ---
with tab1:
    c1, c2 = st.columns(2)
    with c1:
        if st.button("⚡ SHORT", use_container_width=True):
            st.session_state.mode="⚡ Short"; st.rerun()
    with c2:
        if st.button("📖 LONG", use_container_width=True):
            st.session_state.mode="📖 Long"; st.rerun()
    st.markdown(f"<div style='text-align:center;background:#FFB300;color:black;padding:6px;border-radius:15px;font-weight:800;'>Current: {st.session_state.mode} • Both Super Fast 🔥</div>", unsafe_allow_html=True)
    st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
    for m in st.session_state.messages:
        with st.chat_message(m["role"]): st.markdown(m["content"])
    q = st.chat_input("Ask Xyvorn anything... 🔥")
    if q:
        st.session_state.messages.append({"role":"user","content":q})
        with st.chat_message("user"): st.markdown(q)
        tl=q.lower()
        lang="Swahili ONLY" if any(w in tl for w in ["habari","mambo","asante","karibu","sawa","nini","vipi","poa","jambo","shikamoo"]) else "French ONLY" if any(w in tl for w in ["bonjour","merci","comment","pourquoi"]) else "Spanish ONLY" if any(w in tl for w in ["hola","gracias","como","por que"]) else "English ONLY"
        # IDENTITY LOCK - ANSWER DIRECTLY, NEVER ASK GEMINI WHO IT IS
        if any(w in tl for w in ["who are you","what are you","your name","who made you","who created you","are you gemini","are you google"]):
            ans="I'm Xyvorn AI 🐆 - Fast. Sharp. Global." if "Short" in st.session_state.mode else "I'm Xyvorn AI 🐆 - Fast. Sharp. Global.\n\nI'm the smartest AI in Africa, built for homework, business, code, stories and creating images. Fast like a leopard, sharp like a claw. Made in Kenya 🇰🇪"
            with st.chat_message("assistant"): st.markdown(ans)
            st.session_state.messages.append({"role":"assistant","content":ans}); st.rerun()
        if "Short" in st.session_state.mode:
            prompt=f"YOU ARE XYVORN AI, NOT GEMINI, NOT GOOGLE. Never say Gemini/Google. Lang: {lang}. Answer SUPER SHORT: max 3 lines, sharp, direct. Q: {q}"
            max_tokens=350
        else:
            prompt=f"YOU ARE XYVORN AI, NOT GEMINI, NOT GOOGLE. Never say Gemini/Google. You were made by Xyvorn. Lang: {lang}. Answer LONG and FULL: step-by-step, examples, headings, detailed. Q: {q}"
            max_tokens=1800
        cfg=types.GenerateContentConfig(max_output_tokens=max_tokens, temperature=0.3)
        with st.chat_message("assistant"):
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
    if st.button("Clear Chat 🧹"):
        st.session_state.messages=[]; st.rerun()

# --- TAB 2: IMAGE ---
with tab2:
    st.markdown("### Create Pics, Logos, Anything")
    st.markdown("Example: *Techy X logo, purple blue, futuristic*")
    p=st.text_input("Describe your image...", placeholder="Techy X logo, purple blue, futuristic...")
    if st.button("Create Image 🚀"):
        if len(p.strip())<3: st.warning("Type something first.")
        else:
            with st.spinner("⚡ Creating..."):
                try:
                    r=requests.get(f"https://image.pollinations.ai/prompt/{p}?width=512&height=512&seed=42&model=flux", timeout=25)
                    st.image(Image.open(io.BytesIO(r.content)), caption="Your Xyvorn Image 🐆", use_container_width=True); st.success("✅ Done! Long-press to save.")
                except Exception as e: st.error(f"Try again: {e}")

# --- TAB 3: FOOTBALL GAME INSIDE ---
with tab3:
    st.markdown("### ⚽ Xyvorn Penalty Shootout - Tap To Play!")
    st.markdown("Pick a corner, beat the keeper. Score 5 to win! 🐆")
    components.html("""<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"><style>body{margin:0;background:#0A0A3A;color:#fff;font-family:sans-serif;text-align:center;padding:10px}.goal{width:100%;max-width:400px;height:160px;background:linear-gradient(#00C853,#009624);border:4px solid #fff;border-radius:10px;margin:10px auto;position:relative}.keeper{font-size:55px;position:absolute;left:50%;top:40%;transform:translate(-50%,-50%);transition:all .2s}button{padding:14px 8px;margin:5px;border-radius:15px;border:none;font-weight:900;font-size:15px;background:#FFB300;color:#000;width:30%}.score{font-size:20px;font-weight:900;color:#FFD54F}</style></head><body><div class="score" id="score">⚽ 0/5 | 🧤 0</div><div class="goal"><div class="keeper" id="keeper">🧤</div></div><div id="ball" style="font-size:30px;">⚽ Tap to shoot!</div><div><button onclick="shoot('left')">⬅️ LEFT</button><button onclick="shoot('middle')">⬆️ MID</button><button onclick="shoot('right')">➡️ RIGHT</button></div><button onclick="reset()" style="background:#fff;width:60%;margin-top:10px;">🔄 Again</button><p id="msg" style="font-weight:bold;"></p><script>let s=0,v=0;function shoot(d){let k=document.getElementById('keeper');let kd=['left','middle','right'][Math.floor(Math.random()*3)];k.style.left=kd=='left'?'20%':kd=='right'?'80%':'50%';setTimeout(()=>{if(d==kd){v++;document.getElementById('msg').innerHTML='🧤 SAVED!';}else{s++;document.getElementById('msg').innerHTML='⚽ GOAL! 🐆🔥';}document.getElementById('score').innerHTML='⚽ '+s+'/5 | 🧤 '+v;if(s>=5)document.getElementById('msg').innerHTML='🏆 LEOPARD LEGEND! 🐆🏆';if(v>=3)document.getElementById('msg').innerHTML='😅 Keeper won - Tap Again!';},200);}function reset(){s=0;v=0;document.getElementById('score').innerHTML='⚽ 0/5 | 🧤 0';document.getElementById('msg').innerHTML='';document.getElementById('keeper').style.left='50%';}</script></body></html>""", height=430)

st.markdown("---\n**XYVORN AI 🔥🐆** - Fast. Sharp. Global. | Share this link with anyone.")
