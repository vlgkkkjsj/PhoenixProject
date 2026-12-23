
import hashlib
import json

import streamlit as st
import pandas as pd

from pathlib import Path
from tempfile import TemporaryDirectory

from modules.importer import (
    import_file,
    get_excel_sheets,
    EXCEL_EXTENSIONS
)
from frontend.components import (
    prepare_dataframe_for_display
)

from modules.cleaner import DataCleaner
from modules.data_pipeline import DataPipeline

from frontend.session_manager import (
    save_results,
    has_results
)

from frontend.components import (
    render_page_header,
    render_metrics
)


def save_uploaded_file(uploaded_file, directory):

    extension = Path(
        uploaded_file.name
    ).suffix.lower()

    file_path = (
        Path(directory)
        / f"input{extension}"
    )

    file_path.write_bytes(
        uploaded_file.getvalue()
    )

    return file_path


def get_source_signature(uploaded_file, settings):

    digest = hashlib.sha256()

    digest.update(
        uploaded_file.getvalue()
    )

    digest.update(
        json.dumps(
            settings,
            sort_keys=True
        ).encode("utf-8")
    )

    return digest.hexdigest()


def render_import_settings(
    file_path,
    widget_prefix
):

    st.subheader(
        "Configuração da importação"
    )

    extension = Path(
        file_path
    ).suffix.lower()

    settings = {
        "sheet_name": 0,
        "header": 0,
        "separator": None,
        "encoding": "utf-8-sig"
    }

    col1, col2 = st.columns(2)

    with col1:

        if extension in EXCEL_EXTENSIONS:

            sheets = get_excel_sheets(
                file_path
            )

            settings["sheet_name"] = st.selectbox(
                "Selecione a aba",
                options=sheets,
                key=f"{widget_prefix}_sheet"
            )

        else:

            separators = {
                "Detecção automática": None,
                "Vírgula (,)": ",",
                "Ponto e vírgula (;)": ";",
                "Tabulação": "\t",
                "Barra vertical (|)": "|"
            }

            selected_separator = st.selectbox(
                "Separador",
                options=list(separators.keys()),
                key=f"{widget_prefix}_separator"
            )

            settings["separator"] = separators[
                selected_separator
            ]

    with col2:

        header_row = st.number_input(
            "Linha do cabeçalho",
            min_value=1,
            value=1,
            step=1,
            key=f"{widget_prefix}_header"
        )

        settings["header"] = int(header_row) - 1

    if extension == ".csv":

        settings["encoding"] = st.selectbox(
            "Codificação do arquivo",
            options=[
                "utf-8-sig",
                "cp1252",
                "latin-1"
            ],
            key=f"{widget_prefix}_encoding"
        )

    st.divider()

    return settings


def render_validation_rules(
    columns,
    widget_key
):

    rules = pd.DataFrame({
        "Coluna": columns,
        "Obrigatória": False,
        "Numérica": False,
        "Data": False
    })

    edited_rules = st.data_editor(
        rules,
        hide_index=True,
        width="stretch",
        num_rows="fixed",
        disabled=["Coluna"],
        column_config={

            "Coluna": st.column_config.TextColumn(
                "Coluna",
                width="large"
            ),

            "Obrigatória": st.column_config.CheckboxColumn(
                "Obrigatória",
                help="Não permite valores ausentes."
            ),

            "Numérica": st.column_config.CheckboxColumn(
                "Numérica",
                help="Valida valores numéricos."
            ),

            "Data": st.column_config.CheckboxColumn(
                "Data",
                help="Valida valores de data."
            )
        },

        key=widget_key
    )

    required_columns = edited_rules.loc[
        edited_rules["Obrigatória"],
        "Coluna"
    ].tolist()

    numeric_columns = edited_rules.loc[
        edited_rules["Numérica"],
        "Coluna"
    ].tolist()

    date_columns = edited_rules.loc[
        edited_rules["Data"],
        "Coluna"
    ].tolist()

    return (
        required_columns,
        numeric_columns,
        date_columns
    )


def render_upload():

    render_page_header(
        "Importação de dados",
        "Importe uma planilha e configure "
        "as regras de processamento."
    )

    upload_version = st.session_state.get(
        "upload_version",
        0
    )

    uploaded_file = st.file_uploader(
        "Selecione um arquivo",
        type=["xlsx", "xls", "xlsm", "csv"],
        accept_multiple_files=False,
        key=f"upload_{upload_version}"
    )

    if uploaded_file is None:

        st.info(
            "Selecione um arquivo para continuar."
        )

        return

    try:

        with TemporaryDirectory() as directory:

            file_path = save_uploaded_file(
                uploaded_file,
                directory
            )

            file_signature = get_source_signature(
                uploaded_file,
                {
                    "filename": uploaded_file.name,
                    "upload_version": upload_version
                }
            )

            settings = render_import_settings(
                file_path,
                widget_prefix=file_signature
            )

            source_signature = get_source_signature(
                uploaded_file,
                {
                    **settings,
                    "filename": uploaded_file.name
                }
            )

            dataframe = import_file(
                str(file_path),
                **settings
            )

            st.subheader(
                "Informações do arquivo"
            )

            render_metrics([
                {
                    "label": "Registros",
                    "value": len(dataframe)
                },
                {
                    "label": "Colunas",
                    "value": len(dataframe.columns)
                },
                {
                    "label": "Tamanho (KB)",
                    "value": round(
                        uploaded_file.size / 1024,
                        2
                    )
                }
            ])

            st.divider()

            st.subheader(
                "Pré-visualização"
            )

            st.caption(
                "Visualização dos primeiros "
                "10 registros importados."
            )

            st.dataframe(
                prepare_dataframe_for_display(
                    dataframe.head(10)
                ),
                width="stretch",
                hide_index=True
            )
            st.divider()

            cleaner = DataCleaner(
                dataframe.copy(deep=True)
            )

            cleaned_preview, _ = cleaner.clean()

            columns = list(
                cleaned_preview.columns
            )

            if not columns:

                st.warning(
                    "Nenhuma coluna válida foi "
                    "identificada após a limpeza."
                )

                return

            st.subheader(
                "Regras de validação"
            )

            st.caption(
                "As regras utilizam os nomes "
                "das colunas após a limpeza."
            )

            validation_key = (
                f"{upload_version}_{source_signature}"
            )

            with st.form(
                f"validation_form_{validation_key}"
            ):

                (
                    required_columns,
                    numeric_columns,
                    date_columns
                ) = render_validation_rules(
                    columns,
                    widget_key=(
                        f"validation_{validation_key}"
                    )
                )

                submitted = st.form_submit_button(
                    "Processar arquivo",
                    width="stretch"
                )

            if submitted:

                conflicting_columns = (
                    set(numeric_columns)
                    & set(date_columns)
                )

                if conflicting_columns:

                    st.error(
                        "Uma coluna não pode ser "
                        "configurada simultaneamente "
                        "como numérica e data: "
                        + ", ".join(
                            sorted(conflicting_columns)
                        )
                    )

                    return

                with st.spinner(
                    "Processando dados..."
                ):

                    pipeline = DataPipeline(
                        input_file=file_path,
                        required_columns=required_columns,
                        numeric_columns=numeric_columns,
                        date_columns=date_columns,
                        **settings
                    )

                    results = pipeline.run()

                    save_results(
                        results,
                        uploaded_file.name,
                        source_signature=source_signature
                    )

                st.rerun()

            if (
                has_results()
                and st.session_state.get(
                    "source_signature"
                ) == source_signature
            ):

                st.success(
                    "Processamento concluído!"
                )

                st.caption(
                    "Acesse a Visão geral para "
                    "consultar os resultados."
                )

            elif has_results():

                st.warning(
                    "Os resultados atuais pertencem "
                    "a uma importação anterior. "
                    "Processe este arquivo para "
                    "atualizá-los."
                )

    except Exception as error:

        st.error(
            f"Falha no processamento: {error}"
        )
