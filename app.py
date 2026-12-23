import streamlit as st
from debate import debate

st.title("AI Debate Arena")
motion = st.text_input("Motion", "Schools should ban smartphones")
rounds = st.slider("Maximum rounds", 1, 3, 2)
if st.button("Start debate"):
    try:
        with st.spinner("Agents are debating..."):
            result = debate(motion, rounds, log=st.write)
        v = result["verdict"]
        st.success(f"Winner: {v.get('winner')} | rounds: {result['rounds']}")
    except Exception as e:
        st.error(f"Run failed: {e}")
