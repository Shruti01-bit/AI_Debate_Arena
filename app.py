import html
import streamlit as st
from debate import debate, MODEL, CON_MODEL, JUDGE_MODEL

st.set_page_config(page_title="AI Debate Arena", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
.stApp {background: radial-gradient(circle at top, #1b2340, #0b0e17 60%); color:#e8eaf2;}
.stApp, .stApp p, .stApp input, .stApp button {font-family:'Inter',sans-serif;}
header[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:980px; padding-top:3rem;}
.hero {text-align:center; margin-bottom:2rem;}
.hero h1 {font-size:3rem; font-weight:800; padding:0;
  background:linear-gradient(90deg,#4ade80,#60a5fa,#f472b6);
  -webkit-background-clip:text; -webkit-text-fill-color:transparent;}
.hero p {color:#9aa3bd;}
.agents {display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin-bottom:1.5rem;}
.agent, .card, .verdict {background:#141a2b; border:1px solid #262e47; border-radius:14px; padding:16px 20px;}
.agent {border-top:3px solid var(--c); text-align:center;}
.agent small {display:block; color:#9aa3bd; overflow-wrap:anywhere;}
.card {border-left:4px solid var(--c); margin:12px 0; width:85%; line-height:1.7;}
.card.con {margin-left:15%;}
.tag {color:var(--c); font-weight:600; font-size:.8rem; letter-spacing:.08em;}
.verdict {text-align:center; margin-top:1.5rem; border-color:#60a5fa;}
.verdict h2 {padding:.3rem 0;}
.stApp label p {color:#c7cce0;}
.stButton button {background:linear-gradient(90deg,#2563eb,#7c3aed); color:white; border:0; border-radius:10px; padding:.7rem;}
</style>
""", unsafe_allow_html=True)

COLORS = {"PRO": "#4ade80", "CON": "#f472b6", "JUDGE": "#60a5fa"}

def clean(text):
    return html.escape(str(text)).replace("$", "&#36;").replace("\n", "<br>")

def block(content):
    st.markdown(content, unsafe_allow_html=True)

block('<div class="hero"><h1>AI Debate Arena</h1>'
      '<p>Two agents argue. A judge decides who wins.</p></div>')

cards = "".join(
    f'<div class="agent" style="--c:{COLORS[n]}"><b>{n}</b><small>{m}</small></div>'
    for n, m in (("PRO", MODEL), ("CON", CON_MODEL), ("JUDGE", JUDGE_MODEL)))
block(f'<div class="agents">{cards}</div>')

motion = st.text_input("Motion", "Schools should ban smartphones")
rounds = st.slider("Maximum rounds", 1, 3, 1)

def show(message):
    if message.startswith("JUDGE:"):
        return
    header, text = message.strip().split(": ", 1)
    side = header.split()[0]
    block(f'<div class="card {side.lower()}" style="--c:{COLORS[side]}">'
          f'<div class="tag">{header.upper()}</div>{clean(text)}</div>')

if st.button("Start debate", use_container_width=True):
    try:
        with st.spinner("Agents are debating..."):
            result = debate(motion, rounds, log=show)
    except Exception as e:
        st.error(f"Run failed: {e}")
        st.stop()
    v = result["verdict"]
    block(f'<div class="verdict"><div class="tag" style="--c:#60a5fa">VERDICT</div>'
          f'<h2>Winner: {clean(v.get("winner", "-")).upper()}</h2>'
          f'<p><b>PRO {clean(v.get("pro_score", "-"))}/10 &nbsp;|&nbsp; '
          f'CON {clean(v.get("con_score", "-"))}/10</b></p>'
          f'<p>{clean(v.get("reason", ""))}</p></div>')