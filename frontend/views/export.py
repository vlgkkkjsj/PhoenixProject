
from pathlib import Path
from tempfile import TemporaryDirectory

import streamlit as st

from openpyxl import load_workbook

from modules.exporter import export_excel
from modules.report_generator import ReportGenerator

from frontend.session_manager import get_results

from frontend.constants import EXCEL_MIME_TYPE

from frontend.components import (
    render_page_header,
    render_metrics,
    require_results
)


def get_base_filename():

    filename = st.session_state.get(
        "file_name"
    ) or "phoenix"

    return Path(filename).stem


def validate_excel_file(file_path):

    workbook = load_workbook(
        file_path,
        read_only=True
    )

    try:

        if not workbook.sheetnames:

            raise ValueError(
                "O arquivo não possui abas válidas."
            )

    finally:

        workbook.close()


def generate_cleaned_file(results):

    with TemporaryDirectory() as directory:

        file_path = (
            Path(directory)
            / "cleaned_data.xlsx"
        )

        export_excel(
            results["cleaned_data"],
            str(file_path)
        )

        validate_excel_file(file_path)

        return file_path.read_bytes()


def generate_report_file(results):

    with TemporaryDirectory() as directory:

        file_path = (
            Path(directory)
            / "phoenix_report.xlsx"
        )

        generator = ReportGenerator(results)

        generator.generate(
            str(file_path)
        )

        validate_excel_file(file_path)

        return file_path.read_bytes()


def render_export_metrics(results):

    dataframe = results["cleaned_data"]

    render_metrics([
        {
            "label": "Registros tratados",
            "value": len(dataframe)
        },
        {
            "label": "Colunas finais",
            "value": len(dataframe.columns)
        },
        {
            "label": "Opções de exportação",
            "value": 2
        }
    ])


def render_export_card(
    title,
    description,
    features,
    filename,
    state_key,
    generator,
    button_label,
    results
):

    with st.container(border=True):

        st.subheader(title)

        st.caption(description)

        st.divider()

        for feature in features:

            st.markdown(f"✓ {feature}")

        st.divider()

        st.caption(filename)

        if st.button(
            button_label,
            key=f"generate_{state_key}",
            width="stretch"
        ):

            st.session_state[state_key] = None

            try:

                with st.spinner(
                    "Gerando arquivo..."
                ):

                    file_bytes = generator(
                        results
                    )

                    st.session_state[state_key] = (
                        file_bytes
                    )

            except Exception as error:

                st.error(
                    f"Falha na exportação: {error}"
                )

        file_bytes = st.session_state.get(
            state_key
        )

        if file_bytes is not None:

            st.success(
                "Arquivo disponível para download."
            )

            st.caption(
                f"Tamanho: "
                f"{len(file_bytes) / 1024:.1f} KB"
            )

            st.download_button(
                label="Baixar arquivo",
                data=file_bytes,
                file_name=filename,
                mime=EXCEL_MIME_TYPE,
                key=f"download_{state_key}",
                width="stretch",
                on_click="ignore"
            )


def render_export_information():

    with st.container(border=True):

        st.subheader(
            "Privacidade dos dados"
        )

        st.caption(
            "Os arquivos gerados permanecem "
            "disponíveis durante a sessão atual."
        )

        st.info(
            "O relatório completo contém os dados "
            "originais e tratados. Verifique seu "
            "conteúdo antes de compartilhá-lo."
        )


def render_export():

    render_page_header(
        "Exportação",
        "Exporte seus dados tratados "
        "e relatórios de processamento."
    )

    if not require_results():

        return

    results = get_results()

    st.success(
        "Dados disponíveis para exportação."
    )

    st.caption(
        "Arquivo de origem: "
        + str(
            st.session_state.get("file_name")
        )
    )

    render_export_metrics(results)

    st.divider()

    base_filename = get_base_filename()

    col1, col2 = st.columns(2)

    with col1:

        render_export_card(
            title="Dados tratados",
            description=(
                "Planilha contendo os registros "
                "após o processamento."
            ),
            features=[
                "Dados processados",
                "Cabeçalhos normalizados",
                "Formato Excel"
            ],
            filename=(
                f"{base_filename}_tratadas.xlsx"
            ),
            state_key="cleaned_file",
            generator=generate_cleaned_file,
            button_label="Gerar planilha",
            results=results
        )

    with col2:

        render_export_card(
            title="Relatório completo",
            description=(
                "Documentação detalhada "
                "da análise dos dados."
            ),
            features=[
                "Resumo executivo",
                "Estatísticas e validação",
                "Auditoria completa"
            ],
            filename=(
                f"{base_filename}_relatorio.xlsx"
            ),
            state_key="report_file",
            generator=generate_report_file,
            button_label="Gerar relatório",
            results=results
        )

    st.divider()

    render_export_information()
