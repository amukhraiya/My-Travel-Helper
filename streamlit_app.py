import streamlit as st

from utils.sentence_autocomplete import (
    get_sentence_completions,
    sentence_autocomplete,
)


st.set_page_config(
    page_title="Trip Planning Assistant",
    page_icon="✈",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f7fbff 0%, #eef5ff 100%);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "trip_prompt" not in st.session_state:
    st.session_state.trip_prompt = ""


st.title("Where would you like to go?")
st.caption("Start typing a trip request. Press Tab to accept the inline completion.")

prompt = st.session_state.get("trip_prompt", "")
prompt = sentence_autocomplete(
    value=prompt,
    completions=get_sentence_completions(prompt),
    key="trip_prompt",
)

with st.expander("Your request"):
    st.write(prompt if prompt.strip() else "Start typing a trip request.")