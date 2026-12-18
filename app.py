import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="School Library System", layout="wide")

firebase = st.secrets.get("firebase", {})
required_firebase_keys = ("apiKey", "authDomain", "projectId", "appId")
missing_keys = [key for key in required_firebase_keys if not firebase.get(key)]

if missing_keys:
    st.error(
        "Firebase is not configured. Add the Firebase web app settings to "
        "Streamlit Secrets; see FIREBASE_SETUP.md."
    )
    st.stop()

html_path = Path(__file__).with_name("school-library-system-v5.html")
html = html_path.read_text(encoding="utf-8")
firebase_config = json.dumps(dict(firebase)).replace("<", "\\u003c")
html = html.replace(
    "<!-- FIREBASE_CONFIG -->",
    f"<script>window.__LIBRARY_FIREBASE_CONFIG__ = {firebase_config};</script>",
    1,
)

components.html(html, height=1200, scrolling=True)
