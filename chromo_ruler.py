import streamlit as st
import random

EVENTS = [
    ["Ignore", "Fix roughly", "Perfect balance", "Freeze time", "Split reality"],
    ["Control it", "Leave it", "Balance it", "Destroy it", "Clone it"],
    ["Destroy it", "Control it", "Fix it safely", "Trap it", "Merge with it"]
]

def start():
    st.session_state.level = 0
    st.session_state.choices = None
    st.session_state.correct = None
    st.session_state.answered = False

if "level" not in st.session_state:
    start()

st.write(f"Level: {st.session_state.level + 1}")

# 🔥 SHUFFLE ONLY ONCE PER LEVEL
if st.session_state.choices is None:
    base = EVENTS[st.session_state.level % len(EVENTS)].copy()
    random.shuffle(base)

    st.session_state.choices = base
    st.session_state.correct = base[0]  # first is correct after shuffle

# 👇 THIS LINE PROVES SHUFFLE
st.write("ORDER:", st.session_state.choices)

choice = st.radio("Choose:", st.session_state.choices, key=f"lvl_{st.session_state.level}")

if st.button("Confirm") and not st.session_state.answered:
    st.session_state.answered = True

    if choice == st.session_state.correct:
        st.success("Correct")
    else:
        st.error("Wrong")

if st.session_state.answered:
    if st.button("Next"):
        st.session_state.level += 1
        st.session_state.choices = None   # 🔥 RESET → new shuffle
        st.session_state.correct = None
        st.session_state.answered = False
        st.rerun()
