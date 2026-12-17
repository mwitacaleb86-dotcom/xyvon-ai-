import streamlit as st
from google import genai
import os
import base64
import requests
import xml.etree.ElementTree as ET
import urllib.parse
import re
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

def detect_language_fast(text):
    t = text.lower().strip()
    words = set(re.findall(r"[a-zà-ÿñç'\u0600-\u06FF\u4E00-\u9FFF\u0900-\u097F\u0400-\u04FF\u3040-\u30FF\uAC00-\uD7AF\u0E00-\u0E7F]+", t))
    if re.search(r'[\u0600-\u06FF]', text):
        if any(w in words for w in ["salam","chotor","khodahafez","man","to","chi","in"]): return "Persian"
        if any(w in words for w in ["mera","aap","kya","hai","mein","nahi"]): return "Urdu"
        return "Arabic"
    if re.search(r'[\u4E00-\u9FFF]', text): return "Chinese"
    if re.search(r'[\u0900-\u097F]', text):
        if any(w in words for w in ["amar","tumi","kemon","ki","kore"]): return "Bengali"
        return "Hindi"
    if re.search(r'[\u0980-\u09FF]', text): return "Bengali"
    if re.search(r'[\u0B80-\u0BFF]', text): return "Tamil"
    if re.search(r'[\u0C00-\u0C7F]', text): return "Telugu"
    if re.search(r'[\u0C80-\u0CFF]', text): return "Kannada"
    if re.search(r'[\u0D00-\u0D7F]', text): return "Malayalam"
    if re.search(r'[\u0E00-\u0E7F]', text): return "Thai"
    if re.search(r'[\u10A0-\u10FF]', text): return "Georgian"
    if re.search(r'[\u0590-\u05FF]', text): return "Hebrew"
    if re.search(r'[\u0400-\u04FF]', text):
        if any(w in words for w in ["privet","spasibo","pochemu","kak","gde","chto","ya","ti","mi"]): return "Russian"
        if any(w in words for w in ["pryvit","dyakuyu","shcho","yak","de"]): return "Ukrainian"
        if any(w in words for w in ["zdravo","blagodarya","kak","kade","zashto"]): return "Bulgarian"
        return "Russian"
    if re.search(r'[\u3040-\u30FF]', text): return "Japanese"
    if re.search(r'[\uAC00-\uD7AF]', text): return "Korean"
    if re.search(r'[\u1200-\u137F]', text): return "Amharic"
    if re.search(r'[\u0370-\u03FF]', text): return "Greek"
    LANG_DICT = {
        "Swahili": ["habari","mambo","asante","karibu","sawa","nini","vipi","poa","samahani","jina","nataka","nina","wewe","sasa","mzuri","sana","lini","wapi","nani","kwanini","tafadhali","ndiyo","hapana","rafiki","mimi","yako","yangu","ni","a","je","unaitwa","una","sema","nip","nisaidie"],
        "French": ["bonjour","merci","comment","pourquoi","vous","etes","avec","dans","cest","je","tu","nous","quelle","quel","quand","ou","bonsoir","salut","svp","aide","moi","toi","oui","non","qui","quoi"],
        "Spanish": ["hola","gracias","como","porque","donde","cuando","quiero","tengo","buenos","buenas","cual","quien","estoy","eres","vamos","amigo","por","favor","si","no","que"],
        "Portuguese": ["ola","obrigado","obrigada","como","porque","onde","quando","quero","tenho","bom","boa","qual","quem","estou","voce","vamos","amigo","favor","sim","nao"],
        "German": ["hallo","danke","wie","warum","wo","wann","ich","bin","und","ist","was","wieso","bitte","guten","morgen","hilfe","ja","nein","wer"],
        "Italian": ["ciao","grazie","come","perche","dove","quando","voglio","sono","buongiorno","cosa","chi","questo","prego","aiuto","si","no"],
        "Dutch": ["hallo","dank","hoe","waarom","waar","wanneer","ik","ben","en","is","wat","alsjeblieft","goed","morgen","wie","help"],
        "Turkish": ["merhaba","tesekkur","nasil","neden","nerede","ne","zaman","istiyorum","ben","sen","evet","hayir","kim","yardim"],
        "Polish": ["czesc","dziekuje","jak","dlaczego","gdzie","kiedy","chce","mam","jest","dobry","pomoc","tak","nie","kto"],
        "Ukrainian": ["pryvit","dyakuyu","yak","chomu","de","koly","khochu","mayu","dopomoha","tak","ni"],
        "Romanian": ["salut","multumesc","cum","de","ce","unde","cand","vreau","am","ajutor","da","nu","cine"],
        "Hungarian": ["szia","koszonom","hogy","miert","hol","mikor","akarok","van","segitseg","igen","nem","ki"],
        "Czech": ["ahoj","dekuji","jak","proc","kde","kdy","chci","mam","pomoc","ano","ne","kdo"],
        "Swedish": ["hej","tack","hur","varfor","var","nar","jag","vill","har","hjalp","ja","nej","vem"],
        "Norwegian": ["hei","takk","hvordan","hvorfor","hvor","nar","jeg","vil","har","hjelp","ja","nei","hvem"],
        "Danish": ["hej","tak","hvordan","hvorfor","hvor","hvornar","jeg","vil","har","hjaelp","ja","nej","hvem"],
        "Finnish": ["hei","kiitos","miten","miksi","missa","milloin","haluan","minulla","apua","kylla","ei","kuka"],
        "Greek": ["geia","efharisto","pos","giati","pou","pote","thelo","eho","voithia","nai","ohi","poios"],
        "Hebrew": ["shalom","toda","eich","lama","eifo","matay","ani","rotze","ezra","ken","lo","mi"],
        "Indonesian": ["halo","terima","kasih","bagaimana","mengapa","dimana","kapan","saya","mau","tolong","ya","tidak","siapa","apa"],
        "Malay": ["halo","terima","kasih","bagaimana","mengapa","dimana","bila","saya","mahu","tolong","ya","tidak","siapa"],
        "Tagalog": ["kamusta","salamat","paano","bakit","saan","kailan","gusto","ako","tulong","oo","hindi","sino","ano"],
        "Vietnamese": ["xin","chao","cam","on","nhu","the","nao","tai","sao","o","dau","khi","toi","muon","giup","co","khong","ai"],
        "Thai": ["sawasdee","khop","khun","tham","mai","thammai","thi","nai","meua","rai","chan","tong","kan","chuai","chai","khrai"],
        "Hindi": ["namaste","dhanyavad","kaise","kyon","kahan","kab","mujhe","chahiye","madad","haan","nahi","kaun","kya"],
        "Urdu": ["salam","shukriya","kaise","kyon","kahan","kab","mujhe","chahiye","madad","haan","nahi","kaun"],
        "Bengali": ["namaskar","dhonnobad","kemon","keno","kothay","kokhon","amar","chai","sahajjo","ha","na","ke"],
        "Tamil": ["vanakkam","nandri","eppadi","en","enge","eppo","enakku","venum","udhavi","aama","illai","yaar"],
        "Telugu": ["namaste","dhanyavadalu","ela","enduku","ekkada","eppudu","naku","kavali","sahayam","avunu","ledu","evaru"],
        "Somali": ["iska","warka","mahadsanid","sidee","maxaa","waa","iyo","aan","waxaan","caawi","haa","maya","yaa"],
        "Amharic": ["selam","ameseginalehu","ende","lemin","yet","mekniyat"],
        "Yoruba": ["bawo","ese","shey","wetin","abeg","nawa","omo","wahala","se","kin","ni"],
        "Igbo": ["kedu","daalu","biko","nne","nna","ihe","gini","na","nye","aka"],
        "Hausa": ["sannu","ina","kwana","gode","don","allah","yaya","me","ne","kana","taimaka"],
        "Zulu": ["sawubona","ngiyabonga","unjani","kungani","kuphi","nini","ngifuna","ngidinga","siza","yebo","cha","ubani"],
        "Xhosa": ["molo","enkosi","unjani","kutheni","phi","nini","ndifuna","nceda","ewe","hayi","ngubani"],
        "Shona": ["mhoro","ndatenda","sei","kupi","rini","ndinoda","ndibatsire","hongu","kwete","ndiani"],
        "Arabic": ["salam","shukran","kaifa","limadha","ayna","mata","ana","ureed","musaeada","naam","la","man","ahal","marhaba"],
        "Persian": ["salam","mersi","chetor","chera","koja","kai","man","mikham","komak","bale","na","ki"],
        "Kurdish": ["slaw","spas","choni","bo","chi","kewa","le","alîkarî","bale","na","kê"],
        "Pashto": ["salam","manana","sanga","wali","cherta","kala","za","ghwaram","komak","ho","na","sok"],
        "Russian": ["privet","spasibo","kak","pochemu","gde","kogda","khochu","pomogi","da","net","kto","chto"],
        "Bulgarian": ["zdravei","blagodarya","kak","zashto","kade","koga","iskam","pomogni","da","ne","koi"],
        "Serbian": ["zdravo","hvala","kako","zasto","gde","kada","hoću","pomoć","da","ne","ko"],
        "Croatian": ["bok","hvala","kako","zasto","gdje","kada","zelim","pomoc","da","ne","tko"],
        "Slovenian": ["zivjo","hvala","kako","zakaj","kje","kdaj","zelim","pomoc","da","ne","kdo"],
        "Albanian": ["pershendetje","faleminderit","si","pse","ku","kur","dua","ndihme","po","jo","kush"],
        "Macedonian": ["zdravo","blagodaram","kako","zoshto","kade","koga","sakam","pomosh","da","ne","koj"],
        "Georgian": ["gamarjoba","madloba","rogor","ratom","sad","rodes","mindaa","dakhmareba","ki","ara","vin"],
        "Armenian": ["barev","shnorhakalutyun","inch","vor","yerb","uzum","ognutyun","ayo","voch","ov"],
        "Mongolian": ["sain","bayarlalaa","herhen","yaagaad","haa","hedvee","bi","husej","tuslaach","tim","ugui","hen"],
        "Nepali": ["namaste","dhanyabad","kasto","kina","kaha","kahile","malai","chahinchha","madat","ho","hoina","ko"],
        "Sinhala": ["ayubowan","istuti","kohomada","ae","koheda","kavada","mata","one","udav","ow","na","kavda"],
        "Khmer": ["sousdey","orkun","yang","mech","na","nov","khnom","jong","chuoy","baat","te","nae"],
        "Lao": ["sabaidee","khop","jai","sao","pen","yang","yu","sai","tue","souy","sai","bo","phai"],
        "Myanmar": ["mingalaba","kyeizu","be","lo","balo","be","to","lo","chin","ku","nyi","ho","ba","lu"],
        "Malayalam": ["namaskaram","nanni","engane","enthukond","evide","eppol","enikku","venam","sahayam","athe","alla","aaru"],
        "Kannada": ["namaskara","dhanyavadagalu","hege","yake","elli","yavaga","nanage","beku","sahaya","houdu","illa","yaaru"],
        "Gujarati": ["namaste","dhanyavad","kem","kya","kyare","mane","joie","madad","ha","na","kon"],
        "Marathi": ["namaskar","dhanyavad","kasa","ka","kuthe","kevha","mala","pahije","madat","ho","nahi","kon"],
        "Punjabi": ["sat","sri","akal","dhanyavad","kiven","kyon","kithe","kadon","mainu","chahida","madad","han","nahi","kaun"],
        "Odia": ["namaskar","dhanyabad","kemiti","kahinki","kouthi","kebe","mate","darkar","sahajya","han","nahi","kie"],
        "Assamese": ["namaskar","dhanyabad","kenekua","kio","kot","ketia","muk","lage","hohay","hoy","nohoy","kun"],
        "Kinyarwanda": ["muraho","murakoze","ute","kuki","he","ryari","ndashaka","mfashe","yego","oya","ninde"],
        "Luganda": ["oli","otya","webale","lwaki","wa","dii","njagala","nyamba","yee","nedda","ani"],
        "Oromo": ["akkam","galatoomi","maaliif","eessa","yoom","nan","barbaada","gargaarsa","eyyee","lakki","eenuyu"],
        "Tigrinya": ["selam","ameseginalehu","kemey","sintay","abey","meze","hagaz","ewe","aykonen","men"],
        "Akan": ["maakye","meda","wo","ase","den","na","ho","me","pɛ","boa","pa","yɛ","hwɛ","nni"],
        "Ewe": ["ndɔ","akpe","aleke","afika","efi","ɖe","me","le","kpe","de","e","o","ame","ka"],
        "Wolof": ["salaam","jërëjëf","naka","lan","lu","fan","ana","bëgg","na","ndimbal","waaw","déed","kan"],
    }
    best_lang = "English"
    best_score = 0
    for lang_name, keywords in LANG_DICT.items():
        score = len(words.intersection(set(keywords)))
        if score > best_score:
            best_score = score
            best_lang = lang_name
    if best_score >= 1:
        return best_lang
    return "English"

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
def get_google_sources(query):
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36", "Accept-Language": "en-US,en;q=0.9"}
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}&num=8&hl=en"
        r = requests.get(url, timeout=5, headers=headers)
        html = r.text
        out = ""; links = []
        blocks = re.findall(r'<div class="[^"]*g[^"]*".*?<a href="/url\?q=(.*?)&amp.*?<h3[^>]*>(.*?)</h3>', html, re.DOTALL)
        if not blocks:
            blocks = re.findall(r'<a href="/url\?q=(.*?)&amp[^>]*>.*?<h3[^>]*>(.*?)</h3>', html, re.DOTALL)
        for raw_link, raw_title in blocks[:4]:
            clean_link = urllib.parse.unquote(raw_link)
            clean_title = re.sub(r'<.*?>', '', raw_title).strip()
            if "google.com" in clean_link or "youtube.com" in clean_link or not clean_title: continue
            out += f"\n[Google - {clean_title}]: {clean_link}\n"
            links.append(clean_link)
        if not links:
            try:
                b_r = requests.get(f"https://www.bing.com/search?q={urllib.parse.quote(query)}", timeout=5, headers=headers)
                b_html = b_r.text
                b_links = re.findall(r'<a href="(https?://[^"]+)"[^>]*><h2>(.*?)</h2>', b_html)
                for b_link, b_title in b_links[:4]:
                    clean_title = re.sub(r'<.*?>', '', b_title).strip()
                    if "bing.com" in b_link or "microsoft.com" in b_link: continue
                    out += f"\n[Google/Bing - {clean_title}]: {b_link}\n"
                    links.append(b_link)
            except: pass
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

@st.cache_data(ttl=120)
def get_live_news():
    try:
        url = "https://feeds.bbci.co.uk/news/world/rss.xml"
        r = requests.get(url, timeout=6, headers={"User-Agent":"Mozilla/5.0"})
        root = ET.fromstring(r.content)
        out = "### Latest News - LIVE from BBC\n\n"
        for item in root.findall(".//item")[:8]:
            title = item.find("title").text if item.find("title") is not None else ""
            desc
