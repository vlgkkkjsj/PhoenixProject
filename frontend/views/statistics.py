import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from frontend.session_manager import(
    has_results,
    get_results
)
from frontend.charts import (
    apply_chart_layout,
    apply_bar_labels,
    apply_horizontal_bar_layout
)

from frontend.components import (
    render_page_header,
    render_section_header,
    render_metrics,
    require_results
)
from frontend.constants import (
    CHART_BACKGROUND,
    CHART_PRIMARY,
    CHART_SECONDARY
)

CHART_BACKGROUND = "#141414"
CHART_PRIMARY = "#D4D4D4"
CHART_SECONDARY = "#525252"
CHART_TEXT = "#F5F5F5"
CHART_GRID = "#262626"



def render_numeric_summary(profile):

    st.subheader("Estatísticas descritivas")

    st.caption(
        "Medidas estatísticas das colunas numéricas."
    )

    numeric_table = profile["numeric_table"]

    if numeric_table.empty:

        st.info(
            "Nenhuma coluna numérica identificada."
        )

        return

    display_table = numeric_table.rename(
        columns={
            "column": "Coluna",
            "minimum": "Mínimo",
            "maximum": "Máximo",
            "mean": "Média",
            "median": "Mediana",
            "std": "Desvio padrão",
            "min": "Mínimo",
            "max": "Máximo"
        }
    )

    st.dataframe(
        display_table,
        width="stretch",
        hide_index=True
    )

def render_statistics_metrics(profile):

    summary = profile["report"]["summary"]

    col1,col2,col3,col4 = st.columns(4)

    col1.metric(
        "Registros",
        summary["total_rows"]
    )
    col2.metric(
        "Colunas",
        summary["total_columns"]
    )
    col3.metric(
        "Colunas numéricas",
        summary["numeric_columns"]
    )
    col4.metric(
        "Colunas categóricas",
        summary["categorical_columns"]
    )
    

def render_numeric_distribution(dataframe):

    import math
    import numpy as np

    render_section_header(
        "Distribuição numérica",
        "Analise a frequência, dispersão "
        "e distribuição dos valores."
    )

    numeric_columns = list(
        dataframe.select_dtypes(
            include="number"
        ).columns
    )

    if not numeric_columns:

        st.info(
            "Nenhuma coluna numérica disponível."
        )

        return

    selected_column = st.selectbox(
        "Coluna numérica",
        options=numeric_columns,
        key="numeric_distribution_column"
    )

    series = (
        dataframe[selected_column]
        .replace([np.inf, -np.inf], np.nan)
        .dropna()
    )

    if series.empty:

        st.info(
            "A coluna não possui valores "
            "numéricos válidos."
        )

        return

    render_metrics([
        {
            "label": "Mínimo",
            "value": f"{series.min():,.2f}"
        },
        {
            "label": "Máximo",
            "value": f"{series.max():,.2f}"
        },
        {
            "label": "Média",
            "value": f"{series.mean():,.2f}"
        },
        {
            "label": "Mediana",
            "value": f"{series.median():,.2f}"
        }
    ])

    bins = max(
        1,
        min(
            30,
            math.ceil(math.sqrt(len(series)))
        )
    )

    col1, col2 = st.columns([3, 2])

    with col1:

        with st.container(border=True):

            histogram = go.Figure(
                go.Histogram(
                    x=series,
                    nbinsx=bins,
                    marker=dict(
                        color=CHART_PRIMARY,
                        line=dict(
                            color=CHART_BACKGROUND,
                            width=1
                        )
                    )
                )
            )

            apply_chart_layout(
                histogram,
                title="Histograma",
                height=380,
                showlegend=False
            )

            histogram.update_layout(
                bargap=0.08
            )

            histogram.update_xaxes(
                title=str(selected_column),
                showgrid=False
            )

            histogram.update_yaxes(
                title="Frequência",
                tickformat="d"
            )

            st.plotly_chart(
                histogram,
                width="stretch",
                theme=None
            )

    with col2:

        with st.container(border=True):

            boxplot = go.Figure(
                go.Box(
                    y=series,
                    name=str(selected_column),
                    marker_color=CHART_PRIMARY,
                    line_color=CHART_PRIMARY,
                    fillcolor=CHART_SECONDARY,
                    boxpoints="outliers",
                    width=0.35
                )
            )

            apply_chart_layout(
                boxplot,
                title="Boxplot",
                height=380,
                showlegend=False
            )

            boxplot.update_xaxes(
                showgrid=False,
                showticklabels=False
            )

            boxplot.update_yaxes(
                title=str(selected_column)
            )

            st.plotly_chart(
                boxplot,
                width="stretch",
                theme=None
            )


def render_categorical_distribution(dataframe):

    render_section_header(
        "Distribuição categórica",
        "Identifique os valores mais frequentes "
        "e a composição das categorias."
    )

    categorical_columns = [
        column
        for column in dataframe.columns
        if (
            pd.api.types.is_string_dtype(
                dataframe[column].dtype
            )
            or isinstance(
                dataframe[column].dtype,
                pd.CategoricalDtype
            )
            or pd.api.types.is_bool_dtype(
                dataframe[column].dtype
            )
        )
    ]

    if not categorical_columns:

        st.info(
            "Nenhuma coluna categórica disponível."
        )

        return

    selected_column = st.selectbox(
        "Selecione uma coluna categórica",
        options=categorical_columns,
        key="categorical_distribution_column"
    )

    series = (
        dataframe[selected_column]
        .dropna()
        .astype(str)
    )

    if series.empty:

        st.info(
            "Nenhum valor preenchido nesta coluna."
        )

        return

    frequencies = series.value_counts().head(10)

    render_metrics([
        {
            "label": "Valores preenchidos",
            "value": len(series)
        },
        {
            "label": "Categorias distintas",
            "value": series.nunique()
        },
        {
            "label": "Maior frequência",
            "value": int(frequencies.max())
        }
    ])

    maximum = int(frequencies.max())

    with st.container(border=True):

        figure = go.Figure(
            go.Bar(
                x=frequencies.values,
                y=frequencies.index.astype(str),
                orientation="h",
                marker=dict(
                    color=CHART_PRIMARY,
                    cornerradius=4
                ),
                width=0.40,
                text=frequencies.values,
                textposition="outside",
                showlegend=False,
                hovertemplate=(
                    "Categoria: %{y}<br>"
                    "Frequência: %{x}"
                    "<extra></extra>"
                )
            )
        )

        apply_chart_layout(
            figure,
            title="Valores mais frequentes",
            height=max(
                320,
                len(frequencies) * 45 + 140
            ),
            showlegend=False,
            margin=dict(
                l=100,
                r=60,
                t=65,
                b=65
            )
        )

        apply_bar_labels(figure)

        figure.update_xaxes(
            title="Frequência",
            range=[0, maximum * 1.25],
            tickformat="d",
            dtick=max(
                1,
                maximum // 5
            ),
            showgrid=True,
            title_standoff=15
        )

        figure.update_yaxes(
            type="category",
            autorange="reversed",
            showgrid=False,
            automargin=True,
            ticklabelstandoff=12
        )

        figure.update_layout(
            showlegend=False,
            bargap=0.45
        )

        st.plotly_chart(
            figure,
            width="stretch",
            theme=None
        )

    st.caption(
        "Exibindo até 10 categorias. "
        "Valores ausentes não são considerados."
    )



def render_column_completeness(dataframe):

    render_section_header(
        "Completude das colunas",
        "Percentual de valores preenchidos "
        "em cada coluna."
    )

    if dataframe.empty:

        st.info(
            "Não existem registros para análise."
        )

        return

    completeness = (
        dataframe.notna()
        .mean()
        .mul(100)
        .sort_values()
    )

    figure = go.Figure(
        go.Bar(
            x=completeness.values,
            y=completeness.index.astype(str),
            orientation="h",
            marker_color=CHART_PRIMARY,
            text=[
                f"{value:.1f}%"
                for value in completeness.values
            ],
            hovertemplate=(
                "%{y}: %{x:.2f}%"
                "<extra></extra>"
            ),
            width=0.50
        )
    )

    apply_chart_layout(
        figure,
        title="Preenchimento por coluna",
        height=max(
            350,
            min(
                1200,
                len(completeness) * 38 + 120
            )
        ),
        showlegend=False,
        margin=dict(
            l=120,
            r=50,
            t=65,
            b=60
        )
    )

    apply_bar_labels(figure)

    figure.update_xaxes(
        range=[0, 115],
        ticksuffix="%",
        tickvals=[0, 25, 50, 75, 100],
        title="Completude"
    )

    figure.update_yaxes(
        autorange="reversed",
        showgrid=False,
        automargin=True
    )

    st.plotly_chart(
        figure,
        width="stretch",
        theme=None
    )

def render_column_profile(profile):
    st.subheader("Perfil das colunas")

    st.caption(
        "Informações estruturais e indicadores"
        "individuais de cada coluna"
    )

    columns_table = profile["columns_table"]

    if columns_table.empty:
        st.info(
            "Nenhuma coluna disponível para análise."
        )
        return

    display_columns=[
        "column",
        "data_type",
        "total_values",
        "filled_values",
        "missing_values",
        "missing_percentage",
        "unique_values",
        "memory_bytes",
        "type_category"
    ]
    avaliable_columns=[
        column
        for column in display_columns
        if column in columns_table.columns
    ]
    display_table = columns_table[
        avaliable_columns
    ].copy()

    display_table = display_table.rename(
        columns={
            "column": "Coluna",
            "data_type": "Tipo de dado",
            "total_values": "Total de valores",
            "filled_values": "Preenchidos",
            "missing_values": "Ausentes",
            "missing_percentage": "Ausentes (%)",
            "unique_values": "Valores únicos",
            "memory_bytes": "Memória (bytes)",
            "type_category": "Categoria"
        }
    )
    if "Categoria" in display_table.columns:

        display_table["Categoria"] = (
            display_table["Categoria"]
            .replace({
                "numeric": "Numérica",
                "categorical": "Categórica",
                "datetime": "Data e hora",
                "boolean": "Booleana"
            })
        )

    st.dataframe(
        display_table,
        width="stretch",
        hide_index=True
    )


def render_statistics():

    render_page_header(
        "Estatísticas",
        "Explore a distribuição, composição "
        "e características dos seus dados."
    )

    if not require_results():

        return

    results = get_results()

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

        return

    if selected_dataset == "Dados tratados":

        dataframe = results["cleaned_data"]

        profile = results["final_profile"]

    else:

        dataframe = results["original_data"]

        profile = results["original_profile"]

    render_statistics_metrics(profile)

    st.divider()

    render_numeric_summary(profile)

    st.divider()

    render_numeric_distribution(dataframe)

    st.divider()

    render_categorical_distribution(dataframe)

    st.divider()

    render_column_completeness(dataframe)

    st.divider()

    render_column_profile(profile)

