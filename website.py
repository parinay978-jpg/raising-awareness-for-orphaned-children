import requests
import streamlit as st
from streamlit_lottie import st_lottie

st.set_page_config(page_title="Voices of Hope – Awareness", layout="wide")

def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Correct JSON link
lottie_awareness = load_lottieurl("https://lottie.host/11c06ede-c843-4bad-9cbd-3a87903fe5e0/8eZjaFnCkx.json")

st.header("A Home in Every Heart")
st.subheader("Join us in giving love, care, and opportunities to orphaned children.")

# Unpack both columns properly
left_column, right_column = st.columns(2)

with left_column:
    st.write(
        """
        Every child deserves a safe home, love, and the chance to build their dreams.  
        By supporting orphaned children, you can change lives forever.
        """
    )

with right_column:
    if lottie_awareness:
        st_lottie(lottie_awareness, height=250, key="awareness")
    else:
        st.error("Could not load awareness animation.")