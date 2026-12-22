
import streamlit as st

from frontend.session_manager import (
    has_results
)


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

    if dataframe.empty:

        st.info(
            "Nenhum registro disponível."
        )

        return

    st.dataframe(
        dataframe,
        width="stretch",
        hide_index=True
    )
