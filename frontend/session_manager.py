
import streamlit as st

from uuid import uuid4


def initialize_session():

    defaults = {
        "results": None,
        "file_name": None,
        "processed": False,
        "cleaned_file": None,
        "report_file": None,
        "session_id": str(uuid4()),
        "upload_version": 0,
        "source_signature": None
    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


def save_results(
    results,
    file_name,
    source_signature=None
):

    st.session_state["results"] = results

    st.session_state["file_name"] = file_name

    st.session_state["processed"] = True

    st.session_state["cleaned_file"] = None

    st.session_state["report_file"] = None

    st.session_state["session_id"] = str(uuid4())

    st.session_state["source_signature"] = (
        source_signature
    )


def get_results():

    return st.session_state.get("results")


def has_results():

    return (
        st.session_state.get("processed", False)
        and get_results() is not None
    )


def reset_session():

    st.session_state["results"] = None

    st.session_state["file_name"] = None

    st.session_state["processed"] = False

    st.session_state["cleaned_file"] = None

    st.session_state["report_file"] = None

    st.session_state["source_signature"] = None

    st.session_state["session_id"] = str(uuid4())

    st.session_state["upload_version"] = (
        st.session_state.get("upload_version", 0) + 1
    )


def get_session_id():

    return st.session_state.get("session_id")


def start_new_processing():

    reset_session()

    st.session_state["navigation"] = "Importação"
