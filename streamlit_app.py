from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


APP_TITLE = "GlobeFinance"
HTML_FILE = Path(__file__).with_name("Main.html")


st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def load_html() -> str:
    if not HTML_FILE.exists():
        st.error(f"Missing required file: {HTML_FILE.name}")
        st.stop()
    return HTML_FILE.read_text(encoding="utf-8", errors="replace")


st.markdown(
    """
    <style>
      .block-container {
        padding: 0;
        max-width: 100%;
      }
      [data-testid="stHeader"],
      [data-testid="stToolbar"],
      [data-testid="stDecoration"],
      [data-testid="stStatusWidget"],
      #MainMenu,
      footer {
        display: none;
      }
      iframe {
        border: 0;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(load_html(), height=900, scrolling=False)
