
import pandas as pd
import streamlit as st

from frontend.session_manager import (
    get_results
)

from frontend.components import (
    render_page_header,
    render_section_header,
    render_metrics,
    require_results
)


def render_dataset_metrics(results):

    original = results["original_data"]

    cleaned = results["cleaned_data"]

    render_metrics([
        {
            "label": "Registros originais",
            "value": len(original)
        },
        {
            "label": "Registros tratados",
            "value": len(cleaned)
        },
        {
            "label": "Registros removidos",
            "value": len(original) - len(cleaned)
        },
        {
            "label": "Colunas finais",
            "value": len(cleaned.columns)
        }
    ])


def render_active_dataset_metrics(dataframe):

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
            "label": "Valores ausentes",
            "value": int(
                dataframe.isna().sum().sum()
            )
        },
        {
            "label": "Duplicatas exatas",
            "value": int(
                dataframe.duplicated().sum()
            )
        }
    ])


def filter_dataframe(
    dataframe,
    search_term="",
    missing_only=False,
    duplicates_only=False
):

    filtered = dataframe.copy()

    if missing_only:

        filtered = filtered[
            filtered.isna().any(axis=1)
        ]

    if duplicates_only:

        duplicate_mask = dataframe.duplicated(
            keep=False
        )

        filtered = filtered[
            duplicate_mask.reindex(
                filtered.index,
                fill_value=False
            )
        ]

    search_term = search_term.strip()

    if search_term:

        mask = (
            filtered.astype("string")
            .apply(
                lambda column: column.str.contains(
                    search_term,
                    case=False,
                    regex=False,
                    na=False
                )
            )
            .any(axis=1)
        )

        filtered = filtered[mask]

    return filtered


def render_column_selector(
    dataframe,
    widget_prefix
):

    columns = list(dataframe.columns)

    selected_columns = []

    with st.expander(
        "Configurar colunas visíveis",
        expanded=False
    ):

        st.caption(
            "Selecione as colunas que deseja visualizar."
        )

        groups = st.columns(3)

        for index, column in enumerate(columns):

            with groups[index % 3]:

                selected = st.checkbox(
                    str(column),
                    value=True,
                    key=(
                        f"{widget_prefix}"
                        f"_column_{index}"
                    )
                )

                if selected:

                    selected_columns.append(
                        column
                    )

    return selected_columns


def highlight_missing(value):

    if pd.isna(value):

        return (
            "background-color: #30291B;"
            "color: #EAB308;"
        )

    return ""


def render_paginated_dataframe(
    dataframe,
    selected_columns,
    page_size,
    highlight,
    widget_prefix
):

    if dataframe.empty:

        st.info(
            "Nenhum registro corresponde aos filtros."
        )

        return

    if not selected_columns:

        st.warning(
            "Selecione pelo menos uma coluna."
        )

        return

    total_rows = len(dataframe)

    total_pages = max(
        1,
        (total_rows + page_size - 1)
        // page_size
    )

    col1, col2 = st.columns([1, 3])

    with col1:

        page = st.number_input(
            "Página",
            min_value=1,
            max_value=total_pages,
            value=1,
            step=1,
            key=(
                f"{widget_prefix}_page"
                f"_{total_pages}_{page_size}"
            )
        )

    with col2:

        st.caption(
            f"Total de páginas: {total_pages}"
        )

    start = (int(page) - 1) * page_size

    end = min(
        start + page_size,
        total_rows
    )

    page_data = dataframe.iloc[
        start:end
    ][selected_columns]

    if highlight:

        display_data = page_data.style.map(
            highlight_missing
        )

    else:

        display_data = page_data

    st.dataframe(
        display_data,
        width="stretch",
        hide_index=True
    )

    st.caption(
        f"Exibindo registros {start + 1} "
        f"a {end} de {total_rows}."
    )


def render_dataset(
    dataframe,
    widget_prefix
):

    render_active_dataset_metrics(
        dataframe
    )

    st.divider()

    render_section_header(
        "Explorar registros",
        "Pesquise e configure a visualização dos dados."
    )

    search_term = st.text_input(
        "Pesquisar registros",
        placeholder=(
            "Digite um nome, valor ou palavra..."
        ),
        key=f"{widget_prefix}_search"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        missing_only = st.checkbox(
            "Somente incompletos",
            key=f"{widget_prefix}_missing"
        )

    with col2:

        duplicates_only = st.checkbox(
            "Somente duplicados",
            key=f"{widget_prefix}_duplicates"
        )

    with col3:

        highlight = st.checkbox(
            "Destacar valores ausentes",
            value=True,
            key=f"{widget_prefix}_highlight"
        )

    selected_columns = render_column_selector(
        dataframe,
        widget_prefix
    )

    filtered = filter_dataframe(
        dataframe,
        search_term=search_term,
        missing_only=missing_only,
        duplicates_only=duplicates_only
    )

    col1, col2 = st.columns([3, 1])

    with col1:

        st.caption(
            f"{len(filtered)} de "
            f"{len(dataframe)} registros encontrados."
        )

    with col2:

        page_size = st.selectbox(
            "Registros por página",
            options=[10, 25, 50, 100, 250],
            index=1,
            key=f"{widget_prefix}_page_size"
        )

    render_paginated_dataframe(
        dataframe=filtered,
        selected_columns=selected_columns,
        page_size=page_size,
        highlight=highlight,
        widget_prefix=widget_prefix
    )


def render_dataset_comparison(results):

    render_section_header(
        "Comparativo estrutural",
        "Diferenças entre os dados originais e tratados."
    )

    original = results["original_data"]

    cleaned = results["cleaned_data"]

    comparison = pd.DataFrame({

        "Indicador": [
            "Registros",
            "Colunas",
            "Valores ausentes",
            "Duplicatas exatas",
            "Colunas numéricas",
            "Memória utilizada (bytes)"
        ],

        "Original": [
            len(original),
            len(original.columns),
            int(original.isna().sum().sum()),
            int(original.duplicated().sum()),
            len(
                original.select_dtypes(
                    include="number"
                ).columns
            ),
            int(
                original.memory_usage(
                    deep=True
                ).sum()
            )
        ],

        "Tratado": [
            len(cleaned),
            len(cleaned.columns),
            int(cleaned.isna().sum().sum()),
            int(cleaned.duplicated().sum()),
            len(
                cleaned.select_dtypes(
                    include="number"
                ).columns
            ),
            int(
                cleaned.memory_usage(
                    deep=True
                ).sum()
            )
        ]
    })

    comparison["Variação"] = (
        comparison["Tratado"]
        - comparison["Original"]
    )

    st.dataframe(
        comparison,
        width="stretch",
        hide_index=True
    )


def render_data_view():

    render_page_header(
        "Explorador de dados",
        "Inspecione, filtre e compare "
        "os registros do processamento."
    )

    if not require_results(
        "Importe e processe uma planilha "
        "para explorar seus registros."
    ):

        return

    results = get_results()

    render_dataset_metrics(results)

    st.divider()

    selected_dataset = st.segmented_control(
        "Conjunto de dados",
        options=[
            "Dados tratados",
            "Dados originais"
        ],
        default="Dados tratados",
        selection_mode="single"
    )

    if selected_dataset is None:

        st.info(
            "Selecione um conjunto de dados."
        )

        return

    audit_id = str(
        results["audit_report"]
        .get("metadata", {})
        .get("audit_id", "current")
    )

    if selected_dataset == "Dados tratados":

        dataframe = results["cleaned_data"]

        widget_prefix = (
            f"{audit_id}_cleaned"
        )

    else:

        dataframe = results["original_data"]

        widget_prefix = (
            f"{audit_id}_original"
        )

    with st.container(border=True):

        render_dataset(
            dataframe,
            widget_prefix
        )

    st.divider()

    render_dataset_comparison(results)
