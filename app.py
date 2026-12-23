import html
import streamlit as st
from debate import debate, MODEL, CON_MODEL, JUDGE_MODEL

st.set_page_config(page_title="Debate Arena")

st.markdown("""
<style>
h1, h3 {font-family: Georgia, serif; font-weight: 500;}
.block-container {max-width: 700px;}
.turn {padding: 18px 0; border-bottom: 1px solid #ddd8cc; line-height: 1.7;}
.who {font-family: Georgia, serif; font-weight: bold; margin-bottom: 4px;}
.PRO .who {color: #2f5d50;}
.CON .who {color: #9a3b2f;}
</style>
""", unsafe_allow_html=True)

def clean(text):
    return html.escape(str(text)).replace("$", "&#36;").replace("\n", "<br>")

def show(message):
    if message.startswith("JUDGE:"):
        return
    header, text = message.strip().split(": ", 1)
    side = header.split()[0]
    label = "For" if side == "PRO" else "Against"
    st.markdown(f'<div class="turn {side}"><div class="who">{label}</div>{clean(text)}</div>',
                unsafe_allow_html=True)

st.title("Debate Arena")
st.write("Give it a motion. One model argues for it, another against, and a third decides.")

motion = st.text_input("Motion", "Schools should ban smartphones")
rounds = st.radio("Rounds (at most)", [1, 2, 3], horizontal=True)

if st.button("Start the debate", type="primary"):
    try:
        with st.spinner("Debating..."):
            result = debate(motion, rounds, log=show)
    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.stop()
    v = result["verdict"]
    winner = {"pro": "For wins", "con": "Against wins"}.get(v.get("winner"), "It's a tie")
    st.subheader(winner)
    st.write(v.get("reason", ""))
    st.caption(f"Score: For {v.get('pro_score', '-')}, Against {v.get('con_score', '-')} (out of 10)")

st.caption(f"Models: {MODEL} (for), {CON_MODEL} (against), {JUDGE_MODEL} (judge)")