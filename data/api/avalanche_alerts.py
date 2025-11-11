# streamlit_app.py
import streamlit as st
import requests
from bs4 import BeautifulSoup

NOW_URL = "https://www.data-avalanche.org/now?lang=en"

@st.cache_data(ttl=30*60)  # cache for 30 minutes
def fetch_current_conditions():
    r = requests.get(NOW_URL, timeout=15)
    r.raise_for_status()
    html = r.text.lower()
    # very literal checks because the page uses plain text for these states
    no_alert = "no alert" in html
    no_avalanches_10d = "no avalanche these last 10 days" in html
    return no_alert, no_avalanches_10d