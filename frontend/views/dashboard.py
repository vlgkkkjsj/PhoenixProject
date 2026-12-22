
import streamlit as st
import plotly.graph_objects as go

from frontend.session_manager import (
    has_results,
    get_results
)

from frontend.components import (
    render_page_header,
    render_section_header,
    render_metrics,
    render_dataframe
)

from frontend.constants import (
    CHART_PRIMARY,
    CHART_SECONDARY,
    CHART_TERTIARY,
    CHART_TEXT
)

from frontend.charts import (
    apply_chart_layout,
    apply_bar_labels
)


def render_empty_dashboard():

    render_metrics([
        {
            "label": "Registros originais",
            "value": 0
        },
        {
            "label": "Registros tratados",
            "value": 0
        },
        {
            "label": "Duplicatas removidas",
            "value": 0
        },
        {
            "label": "Problemas restantes",
            "value": 0
        }
    ])

    st.divider()

    with st.container(border=True):

        st.subheader(
            "Comece uma nova análise"
        )

        st.caption(
            "Importe uma planilha Excel ou CSV "
            "para visualizar os indicadores, "
            "estatísticas e resultados do processamento."
        )

        st.info(
            "Acesse a página Importação "
            "no menu lateral."
        )


def render_processing_status(results):

    dataframe = results["cleaned_data"]

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        with col1:

            st.success(
                "Processamento concluído"
            )

            st.caption(
                "Arquivo: "
                + str(
                    st.session_state.get(
                        "file_name",
                        "Não informado"
                    )
                )
            )

        with col2:

            st.caption(
                f"{len(dataframe.columns)} colunas"
            )

            st.caption(
                f"{len(dataframe)} registros tratados"
            )


def render_dashboard_metrics(results):

    audit = results["audit_report"]

    cleaning = results["cleaning_report"]

    validation = results["final_validation"]

    rows = audit["rows"]

    render_metrics([
        {
            "label": "Registros originais",
            "value": rows["original_rows"]
        },
        {
            "label": "Registros tratados",
            "value": rows["final_rows"]
        },
        {
            "label": "Duplicatas removidas",
            "value": cleaning["duplicates_removed"]
        },
        {
            "label": "Problemas restantes",
            "value": validation["total_issues"]
        }
    ])


def render_comparison_chart(results):

    audit = results["audit_report"]

    categories = [
        "Registros",
        "Valores ausentes",
        "Problemas"
    ]

    before = [
        audit["rows"]["original_rows"],
        audit["missing_values"]["original_missing_values"],
        audit["validation"]["original_issues"]
    ]

    after = [
        audit["rows"]["final_rows"],
        audit["missing_values"]["final_missing_values"],
        audit["validation"]["final_issues"]
    ]

    figure = go.Figure()

    figure.add_trace(
        go.Bar(
            name="Antes",
            x=categories,
            y=before,
            text=before,
            marker_color=CHART_SECONDARY,
            hovertemplate=(
                "%{x}: %{y}"
                "<extra>Antes</extra>"
            )
        )
    )

    figure.add_trace(
        go.Bar(
            name="Depois",
            x=categories,
            y=after,
            text=after,
            marker_color=CHART_PRIMARY,
            hovertemplate=(
                "%{x}: %{y}"
                "<extra>Depois</extra>"
            )
        )
    )

    apply_chart_layout(
        figure,
        title="Antes e depois",
        height=380,
        margin=dict(
            l=50,
            r=30,
            t=60,
            b=80
        )
    )

    apply_bar_labels(figure)

    figure.update_layout(
        barmode="group",
        bargap=0.35,
        bargroupgap=0.10
    )

    maximum = max(
        max(before),
        max(after),
        1
    )

    figure.update_yaxes(
        range=[0, maximum * 1.25],
        tickformat="d"
    )

    figure.update_xaxes(
        showgrid=False
    )

    st.plotly_chart(
        figure,
        width="stretch",
        theme=None
    )


def render_retention_chart(results):

    rows = results["audit_report"]["rows"]

    original = rows["original_rows"]

    preserved = rows["final_rows"]

    removed = rows["removed_rows"]

    if original == 0:

        st.info(
            "Não existem registros suficientes "
            "para calcular a retenção."
        )

        return

    retention = preserved / original * 100

    figure = go.Figure(
        data=[
            go.Pie(
                labels=[
                    "Preservados",
                    "Removidos"
                ],
                values=[
                    preserved,
                    removed
                ],
                hole=0.75,
                sort=False,
                marker=dict(
                    colors=[
                        CHART_PRIMARY,
                        CHART_TERTIARY
                    ],
                    line=dict(width=0)
                ),
                textinfo="none",
                hovertemplate=(
                    "%{label}: %{value}"
                    "<extra></extra>"
                )
            )
        ]
    )

    apply_chart_layout(
        figure,
        title="Retenção dos dados",
        height=380,
        margin=dict(
            l=25,
            r=25,
            t=60,
            b=65
        )
    )

    figure.add_annotation(
        text=f"{retention:.1f}%",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(
            size=28,
            color=CHART_TEXT
        )
    )

    st.plotly_chart(
        figure,
        width="stretch",
        theme=None
    )


def render_quality_summary(results):

    validation = results["final_validation"]

    render_section_header(
        "Qualidade dos dados",
        "Situação após o processamento."
    )

    render_metrics([
        {
            "label": "Críticos",
            "value": validation["critical"]
        },
        {
            "label": "Erros",
            "value": validation["errors"]
        },
        {
            "label": "Avisos",
            "value": validation["warnings"]
        }
    ])

    if validation["critical"] > 0:

        st.error(
            "Foram identificados problemas críticos. "
            "Consulte a página Qualidade."
        )

    elif validation["errors"] > 0:

        st.warning(
            "Existem erros de validação pendentes."
        )

    elif validation["warnings"] > 0:

        st.info(
            "O processamento foi concluído, "
            "mas existem avisos de validação."
        )

    else:

        st.success(
            "Nenhum problema de validação identificado."
        )


def render_data_preview(results):

    render_section_header(
        "Prévia dos dados tratados",
        "Visualização dos primeiros 10 registros."
    )

    dataframe = results["cleaned_data"]

    render_dataframe(
        dataframe.head(10)
    )

    st.caption(
        f"Exibindo {min(len(dataframe), 10)} "
        f"de {len(dataframe)} registros."
    )


def render_dashboard():

    render_page_header(
        "Visão geral",
        "Inteligência e qualidade dos seus dados."
    )

    if not has_results():

        render_empty_dashboard()

        return

    results = get_results()

    render_processing_status(results)

    render_dashboard_metrics(results)

    st.divider()

    render_section_header(
        "Impacto do processamento",
        "Comparação dos dados originais e tratados."
    )

    col1, col2 = st.columns([2, 1])

    with col1:

        with st.container(border=True):

            render_comparison_chart(results)

    with col2:

        with st.container(border=True):

            render_retention_chart(results)

    st.divider()

    render_quality_summary(results)

    st.divider()

    render_data_preview(results)
