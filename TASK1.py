import streamlit as st
import random

# Page configuration
st.set_page_config(page_title="Dice Rolling Game", page_icon="🎲", layout="centered")

# Title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🎲 Dice Rolling Game</h1>", unsafe_allow_html=True)
st.markdown("---")

# Session state to store results
if "roll_history" not in st.session_state:
    st.session_state.roll_history = []

# Function to roll dice
def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1, die2

# Center buttons using columns
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("🎲 Roll Dice", use_container_width=True):
        d1, d2 = roll_dice()
        total = d1 + d2

        # Save result
        st.session_state.roll_history.append((d1, d2, total))

        st.success("Dice rolled successfully!")

        # Display result in nice cards
        st.markdown("### 🎯 Current Roll Result")

        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric(label="🎲 Dice 1", value=d1)
        with c2:
            st.metric(label="🎲 Dice 2", value=d2)
        with c3:
            st.metric(label="➕ Total", value=total)

        # Fun message
        if d1 == d2:
            st.balloons()
            st.info("🎉 Double rolled! Lucky you!")

# Roll history section
if st.session_state.roll_history:
    st.markdown("---")
    st.markdown("### 📜 Roll History")

    for i, (d1, d2, total) in enumerate(reversed(st.session_state.roll_history), 1):
        st.write(f"Roll {i}: 🎲 {d1} + 🎲 {d2} = **{total}**")

# Reset button
st.markdown("---")
if st.button("🔄 Reset Game"):
    st.session_state.roll_history = []
    st.warning("Game reset successfully!")