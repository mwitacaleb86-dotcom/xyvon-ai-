import streamlit as st
from google import genai
import os
import base64
import requests
import xml.etree.ElementTree as ET
import urllib.parse
from datetime import datetime
from google.genai import types

try:
    from langdetect import detect, DetectorFactory
    DetectorFactory.seed = 0
    HAS_LANGDETECT = True
except:
    HAS_LANGDETECT = False

try:
    from groq import Groq
    HAS_GROQ = True
except:
    HAS_GROQ = False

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
.stApp{background: radial-gradient(1200px 600px at 50% -10%, #2A1A5E 0%, #0A0A2E 55%)!important}
.block-container{max-width:780px!important;padding-top:1rem!important;padding-bottom:130px!important}
.top-bar{background: rgba(255,255,255,0.06);backdrop-filter: blur(12px);border: 1px solid rgba(255,255,255,0.08);border-radius: 18px;padding: 12px 16px;display:flex;justify-content:space-between;align-items:center;margin-bottom:18px;position: sticky; top:0; z-index:99}
.logo-text{font-weight:800;font-size:19px;color:#fff;letter-spacing:-0.3px}
.badge{background: linear-gradient(90deg,#7B2FFF,#B537F2);color:#fff;padding:5px 13px;border-radius:20px;font-size:11px;font-weight:800;letter-spacing:0.5px;box-shadow: 0 4px 18px rgba(123,47,255,0.4)}
div[data-testid="stChatMessage"]{background:transparent!important;border:none!important;padding:8px 0!important;gap:10px!important}
div[data-testid="stChatMessage"] p, div[data-testid="stChatMessage"] li{color:#EDEDF5!important;font-size:16px!important;line-height:1.7!important}
div[data-testid="stChatMessageAvatar"]{background: linear-gradient(135deg,#7B2FFF,#FF6B9D)!important;box-shadow:0 4px 14px rgba(123,47,255,0.4)}
code,pre{color:#FFE082!important;background:#151133!important;border:1px solid #2E2A5A!important;border-radius:12px!important;padding:4px 8px!important}
table{color:#fff!important;background:#17143A!important;width:100%!important;border-radius:12px!important;overflow:hidden!important}
th{background:#2A1A5E!important;color:#fff!important;border:none!important;padding:10px!important}
td{color:#EDEDF5!important;border-top:1px solid #2E2A5A!important;padding:9px!important;font-size:13px!important}
.stButton>button{background: rgba(255,255,255,0.07)!important;color:#fff!important;border:1px solid rgba(255,255,255,0.10)!important;border-radius:18px!important;padding:16px 8px!important;font-size:15px!important;font-weight:600!important;white-space:pre-line!important;height:auto!important;min-height:72px!important;backdrop-filter: blur(10px);transition: all 0.2s ease}
.stButton>button:hover{background: rgba(123,47,255,0.25)!important;border-color:#7B2FFF!important;transform: translateY(-2px);box-shadow: 0 8px 24px rgba(123,47,255,0.3)}
section[data-testid="stSidebar"]{background:#0C0C2E!important;border-right:1px solid #22204A!important}
section[data-testid="stSidebar"] *{color:#fff!important}
section[data-testid="stSidebar"] .stButton>button{background:#1A1A4A!important}
[data-testid="stChatInput"]{background:#17143A!important;border:1px solid #3A3470!important;border-radius:28px!important;box-shadow:0 10px 30px rgba(0,0,0,0.35)!important;padding:4px!important}
[data-testid="stChatInput"] > div{background:#17143A!important}
[data-testid="stChatInput"] div{background:#17143A!important}
[data-testid="stChatInput"] textarea{color:#FFFFFF!important;background:#17143A!important;-webkit-text-fill-color:#FFFFFF!important;caret-color:#fff!important;opacity:1!important;font-size:16px!important}
[data-testid="stChatInput"] textarea::placeholder{color:#8A86B8!important;-webkit-text-fill-color:#8A86B8!important}
[data-testid="stChatInput"] button{color:#fff!important;background:#7B2FFF!important;border-radius:50%!important}
[data-testid="stBottom"]{background:transparent!important}
[data-testid="stBottom"] > div{background:transparent!important}
[data-testid="stBottom"] div{background:transparent!important}
.thinking{color:#C4B5FD!important;font-size:15px!important;font-weight:600!important}
.live-badge{background:#00C853;color:#fff;padding:3px 10px;border-radius:10px;font-size:11px;font-weight:800}
</style>""", unsafe_allow_html=True)

# ===== 3 FREE BRAINS - GEMINI + LLAMA + QWEN AS ONE =====
@st.cache_resource
def get_client():
    k = st.secrets.get("GEMINI_KEY", os.environ.get("GEMINI_KEY",""))
    return genai.Client(api_key=k) if k else None
client = get_client()

@st.cache_resource
def get_groq():
    if not HAS_GROQ: return None
    k = st.secrets.get("GROQ_KEY", os.environ.get("GROQ_KEY",""))
    return Groq(api_key=k) if k else None
groq_client = get_groq()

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

LANG_DICT = {
    "Swahili": ["habari","mambo","asante","karibu","sawa","nini","vipi","poa","shikamoo","jambo","mwalimu","kazi","rafiki","pole","twende","niko","wewe","mimi","sasa","tafadhali","kwaheri","penda","chakula","nyumbani","shule","mtoto","sijui","ndiyo","hapana","kesho","leo","jana","wapi","lini","kwanini","nani","gani","ngapi","lala","kula","soma","andika","tembea","cheza","pesa","daktari","mama","baba","ndugu","dada","kaka","mke","mume","mtu","watu","maji","moto","jua","mwezi","nyota","dunia","maisha","upendo","furaha","huzuni","shida","elimu","afya","serikali","soko","gari","basi","dege","simu","kompyuta","intaneti"],
    "Sheng": ["sasa","poa","mbogi","maze","morrio","fom","nimechill","uko","dame","msee","buda","uko wapi","nini mbaya","sina form","tumechill","uko poa","ni aje","mzinga","mtaani","mta","base","gaza","manzi","chali","mbona","sina","noma","fiti","jaba","kukam","mashada"],
    "French": ["bonjour","merci","comment","pourquoi","je suis","s'il vous plait","au revoir","oui","non","maison","ecole","amour","temps","aujourd'hui","demain","hier","ou est","combien","quel","quelle","parce que","toujours","jamais","beaucoup","bonsoir","madame","monsieur","famille","travail"],
    "Spanish": ["hola","gracias","como","por que","buenos","adios","si","no","por favor","casa","escuela","amor","tiempo","hoy","manana","ayer","donde","cuanto","cual","porque","siempre","nunca","mucho","buenas","familia","trabajo"],
    "German": ["hallo","danke","wie geht","warum","bitte","tschuss","ja","nein","haus","schule","liebe","zeit","heute","morgen","gestern","wo ist","wie viel","welche","weil","immer","nie","viel","guten","familie","arbeit"],
    "Arabic": ["salam","shukran","kayfa","limaza","min fadlak","ma'a salama","na'am","la","sadiqi","bayt","madrasa","hub","waqt","alyawm","ghadan","ams","ayna","kam","ay","lianna","dayiman","abadan","kathir","marhaba","ahlan"],
    "Hindi": ["namaste","dhanyavad","kaise","kyun","kripya","alvida","haan","nahi","mera dost","ghar","school","pyaar","samay","aaj","kal","kahan","kitna","kaun","kyunki","hamesha","kabhi","bahut"],
    "Chinese": ["ni hao","xie xie","zenme","weishenme","qing","zaijian","shi","bu","pengyou","jia","xuexiao","ai","shijian","jintian","mingtian","zuotian","nali","duoshao","shei"],
    "Japanese": ["konnichiwa","arigato","doushite","naze","kudasai","sayonara","hai","iie","tomodachi","ie","gakkou","ai","jikan","kyou","ashita","kinou","doko","ikura","dare"],
    "Korean": ["annyeong","gamsahamnida","wae","eotteoke","juseyo","ne","aniyo","chingu","jib","hakgyo","sarang","sigan","oneul","naeil","eojye","eodi","eolma","nugu"],
    "Russian": ["privet","spasibo","pochemu","kak","pozhaluysta","poka","da","net","dom","shkola","lyubov","vremya","segodnya","zavtra","vchera","gde","skolko","kto"],
    "Turkish": ["merhaba","tesekkur","nasil","neden","lutfen","gule gule","evet","hayir","ev","okul","ask","zaman","bugun","yarin","dun","nerede","ne kadar","kim"],
    "Amharic": ["selam","ameseginalehu","le mn","bet","timhirt","fikir","gize","zare","nege","tinant","yet","mende","man"],
    "Somali": ["salaan","mahadsanid","sidee","maxaa","fadlan","nabadgelyo","haa","maya","saaxiib","guriga","dugsiga","jacayl","waqtiga","maanta","berri","shalay","xagee","immisa","yaa"],
    "Yoruba": ["e nle","e se","bawo","kini","ejo","o dabbo","beeni","rara","ore mi","ile","ile iwe","ife","akoko","loni","lola","ana","nibo","elo","tani"],
    "Igbo": ["ndewo","daalu","kedu","gini","biko","ka omesia","ee","mba","ulo","ulo akwukwo","ihunanya","oge","taa","echi","nnya","ebee","ole","onye"],
    "Zulu": ["sawubona","ngiyabonga","kunjani","kungani","ngicela","hamba kahle","yebo","cha","ikhaya","isikole","uthando","isikhathi","namuhla","kusasa","izolo","kuphi","malini","ubani"],
}
LANG_CODE_MAP = {"sw":"Swahili","fr":"French","es":"Spanish","de":"German","it":"Italian","pt":"Portuguese","ar":"Arabic","hi":"Hindi","ur":"Urdu","zh-cn":"Chinese","zh-tw":"Chinese","ja":"Japanese","ko":"Korean","ru":"Russian","tr":"Turkish","nl":"Dutch","pl":"Polish","am":"Amharic","so":"Somali","yo":"Yoruba","ig":"Igbo","zu":"Zulu","en":"English","af":"Afrikaans","bn":"Bengali","ta":"Tamil","te":"Telugu","mr":"Marathi","pa":"Punjabi","gu":"Gujarati","kn":"Kannada","ml":"Malayalam","th":"Thai","vi":"Vietnamese","id":"Indonesian","ms":"Malay","fil":"Filipino","ha":"Hausa","ne":"Nepali","si":"Sinhala","uk":"Ukrainian","cs":"Czech","sk":"Slovak","hu":"Hungarian","ro":"Romanian","bg":"Bulgarian","hr":"Croatian","sr":"Serbian","sl":"Slovenian","et":"Estonian","lv":"Latvian","lt":"Lithuanian","fi":"Finnish","sv":"Swedish","da":"Danish","no":"Norwegian","el":"Greek","he":"Hebrew","fa":"Persian","ps":"Pashto","my":"Burmese","km":"Khmer","lo":"Lao","mn":"Mongolian","ka":"Georgian","hy":"Armenian","az":"Azerbaijani","kk":"Kazakh","uz":"Uzbek","ky":"Kyrgyz","tg":"Tajik","tk":"Turkmen"}

def detect_lang_full(text):
    tl = text.lower().strip()
    if len(tl) < 3: return "English ONLY"
    for lang, words in LANG_DICT.items():
        for w in words:
            if f" {w} " in f" {tl} " or tl == w or tl.startswith(w+" "):
                if lang in ["Swahili","Sheng","Amharic","Somali","Yoruba","Igbo","Zulu"]:
                    return f"{lang} ONLY"
                count = sum(1 for ww in words if f" {ww} " in f" {tl} ")
                if count >= 2: return f"{lang} ONLY"
    if HAS_LANGDETECT and len(tl) >= 10:
        try:
            code = detect(tl)
            lang = LANG_CODE_MAP.get(code, "English")
            eng_words = ["the","is","are","what","how","why","when","where","who","can","you","me","my","i am","please","help","explain","write","give","tell"]
            if lang != "English" and sum(1 for w in eng_words if f" {w} " in f" {tl} ") >= 3: return "English ONLY"
            if lang == "English": return "English ONLY"
            return f"{lang} ONLY"
        except: pass
    if any('\u0600' <= c <= '\u06FF' for c in text): return "Arabic ONLY"
    if any('\u4e00' <= c <= '\u9fff' for c in text): return "Chinese ONLY"
    if any('\u3040' <= c <= '\u30ff' for c in text): return "Japanese ONLY"
    if any('\uac00' <= c <= '\ud7af' for c in text): return "Korean ONLY"
    if any('\u0400' <= c <= '\u04FF' for c in text): return "Russian ONLY"
    if any('\u0900' <= c <= '\u097F' for c in text): return "Hindi ONLY"
    return "English ONLY"

@st.cache_data(ttl=60)
def get_google_sources_fast(query):
    try:
        g_url = f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}&hl=en-US&gl=US&ceid=US:en"
        r = requests.get(g_url, timeout=4, headers={"User-Agent":"Mozilla/5.0"})
        root = ET.fromstring(r.content)
        out = ""; links = []
        for item in root.findall(".//item")[:5]:
            title = item.find("title").text if item.find("title") is not None else ""
            desc = item.find("description").text if item.find("description") is not None else ""
            link = item.find("link").text if item.find("link") is not None else ""
            if title:
                out += f"\n[Google News - {title}]: {desc[:400]}\n"
                if link: links.append(link)
        return out, links
    except: return "", []

@st.cache_data(ttl=60)
def get_wikipedia_fast(query):
    try:
        s_url = f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(query)}&format=json&srlimit=2"
        r = requests.get(s_url, timeout=4, headers={"User-Agent":"XyvornAI/1.0"})
        results = r.json()["query"]["search"]
        if not results: return "", []
        out = ""; links = []
        for res in results[:1]:
            title = res["title"]
            page_url = f"https://en.wikipedia.org/w/api.php?action=query&prop=extracts&exintro&explaintext&titles={urllib.parse.quote(title)}&format=json"
            pr = requests.get(page_url, timeout=4, headers={"User-Agent":"XyvornAI/1.0"})
            pages = pr.json()["query"]["pages"]
            for pid, page in pages.items():
                extract = page.get("extract","")[:1200]
                if extract:
                    out += f"\n[Wikipedia - {title}]: {extract}\n"
                    links.append(f"https://en.wikipedia.org/wiki/{urllib.parse.quote(title)}")
        return out, links
    except: return "", []

@st.cache_data(ttl=60)
def get_premier_league_table():
    try:
        url = "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/standings"
        r = requests.get(url, timeout=6, headers={"User-Agent":"Mozilla/5.0"})
        data = r.json()
        entries = data["children"][0]["standings"]["entries"]
        out = "### Premier League Table - LIVE\n\n"
        out += f"Updated: {datetime.now().strftime('%d %b %Y, %H:%M')}\n\n"
        out += "| Pos | Team | P | W | D | L | GF | GA | GD | Pts |\n|---|---|---|---|---|---|---|---|---|---|\n"
        for e in entries:
            t = e["team"]; s = e["stats"]
            d = {x["name"]: x["value"] for x in s}
            out += f"| {d.get('rank','')} | {t.get('displayName','')} | {d.get('gamesPlayed','')} | {d.get('wins','')} | {d.get('ties','')} | {d.get('losses','')} | {d.get('pointsFor','')} | {d.get('pointsAgainst','')} | {d.get('pointDifferential','')} | {d.get('points','')} |\n"
        out += "\n<span class='live-badge'>LIVE DATA - ESPN</span> - Real standings, not AI guess."
        return out
    except: return None

@st.cache_data(ttl=60)
def get_live_scores():
    try:
        url = "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/scoreboard"
        r = requests.get(url, timeout=6, headers={"User-Agent":"Mozilla/5.0"})
        data = r.json()
        out = "### Premier League - Live Scores\n\n"
        if not data.get("events"): return "No matches today."
        for ev in data["events"][:12]:
            comp = ev["competitions"][0]
            home = comp["competitors"][0]; away = comp["competitors"][1]
            status = comp.get("status", {}).get("type", {}).get("description", "")
            out += f"**{home['team']['displayName']} {home.get('score','-')} - {away.get('score','-')} {away['team']['displayName']}** - {status}\n\n"
        out += "\n<span class='live-badge'>LIVE DATA - ESPN</span>"
        return out
    except: return None
