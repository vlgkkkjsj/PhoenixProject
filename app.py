import streamlit as st
from frontend.styles import apply_custom_styles
from frontend.views.upload import render_upload
from frontend.views.dashboard import render_dashboard
from frontend.views.data_view import render_data_view
from frontend.views.quality import render_quality
from frontend.views.statistics import (
    render_statistics
)
from frontend.views.audit import (
    render_audit
)

from frontend.session_manager import(
    initialize_session,
    has_results,
    reset_session
)
from frontend.views.export import (
    render_export
)
from frontend.constants import (
    APP_NAME,
    APP_VERSION,
    APP_SUBTITLE,
    PAGES
)
from frontend.session_manager import (
    start_new_processing
)
st.set_page_config(
    page_title=APP_NAME,
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)



def render_sidebar():

    with st.sidebar:

        st.title("◈ PHOENIX")

        st.caption(APP_SUBTITLE)

        st.divider()

        st.caption("WORKSPACE")

        page = st.radio(
            "Navegação",
            options=PAGES,
            label_visibility="collapsed",
            key="navigation"
        )

        st.divider()

        st.caption("STATUS DA SESSÃO")

        if has_results():

            st.success(
                "Dados processados"
            )

            st.caption(
                st.session_state.get(
                    "file_name",
                    "Não informado"
                )
            )

            st.button(
                "Novo processamento",
                width="stretch",
                on_click=start_new_processing
            )

        else:

            st.info(
                "Aguardando importação"
            )

        st.divider()

        st.caption(
            f"{APP_NAME} © 2026"
        )

        st.caption(
            f"Version {APP_VERSION}"
        )

        return page


def render_page(page):

    if page == "Visão geral":

        render_dashboard()

    elif page == "Importação":

        render_upload()

    elif page == "Dados":

        render_data_view()

    elif page == "Qualidade":

        render_quality()

    elif page == "Estatísticas":
        render_statistics()

    elif page == "Auditoria":
        render_audit()

    elif page == "Exportação":

        render_export()

    else:

        st.error(
            "Página não encontrada."
        )



def main():
    initialize_session()
    apply_custom_styles()
    page = render_sidebar()
    render_page(page)

if __name__ == "__main__":
    main()
