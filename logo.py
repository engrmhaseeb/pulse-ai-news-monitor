
from pathlib import Path
import streamlit as st


def render_logo():

    logo_path = Path(__file__).parent / "pulse_logo.png"

    left, center, right = st.columns([1, 2, 1])

    with center:
        st.image(str(logo_path), width=420)
