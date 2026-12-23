
import streamlit as st
import pandas as pd

from frontend.session_manager import (
    has_results
)

def prepare_dataframe_for_display(dataframe):

    display_data = dataframe.copy(deep=True)

    for column in display_data.columns:

        if pd.api.types.is_object_dtype(
            display_data[column]
        ):

            display_data[column] = (
                display_data[column].astype("string")
            )

    return display_data


def render_page_header(title, description):

    st.title(title)

    st.caption(description)

    st.divider()


def render_empty_state(
    message="Importe e processe um arquivo para continuar."
):

    with st.container(border=True):

        st.subheader("Nenhum dado disponível")

        st.caption(message)


def require_results(message=None):

    if has_results():

        return True

    if message is None:

        render_empty_state()

    else:

        render_empty_state(message)

    return False


def render_section_header(
    title,
    description=None
):

    st.subheader(title)

    if description:

        st.caption(description)


def render_metrics(metrics):

    if not metrics:

        return

    columns = st.columns(len(metrics))

    for column, metric in zip(
        columns,
        metrics
    ):

        with column:

            st.metric(
                label=metric["label"],
                value=metric["value"],
                delta=metric.get("delta"),
                help=metric.get("help")
            )
def render_dataframe(dataframe):

    if dataframe is None or dataframe.empty:

        st.info("Nenhum dado disponível.")

        return

    display_data = prepare_dataframe_for_display(
        dataframe
    )

    st.dataframe(
        display_data,
        width="stretch",
        hide_index=True
    )
