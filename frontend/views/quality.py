import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from frontend.constants import (
    CHART_PRIMARY,
    CHART_SECONDARY,
    SUCCESS,
    WARNING,
    ERROR,
    CRITICAL,
    SEVERITY_LABELS,
    CATEGORY_LABELS
)

from frontend.components import (
    render_page_header,
    render_section_header,
    render_metrics,
    require_results
)

from frontend.charts import (
    apply_chart_layout,
    apply_bar_labels
)
from frontend.session_manager import (
    has_results,
    get_results
)

CATEGORY_LABELS = {
    "missing_value":"Valores ausentes",
    "missing_column": "Coluna obrigatória ausente",
    "invalid_numeric": "Valor númerico inválido",
    "invalid_date": "Data inválida",
    "duplicate": "Registro duplicado",
    "empty_dataframe":"Conjunto de dados"
}

SEVERITY_LABELS = {
    "CRITICAL": "Crítico",
    "ERROR": "Erro",
    "WARNING": "Aviso"
}


def render_quality_metrics(validation):

    render_metrics([
        {
            "label": "Problemas identificados",
            "value": validation["total_issues"]
        },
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
            "Existem problemas críticos que "
            "necessitam de atenção."
        )

    elif validation["errors"] > 0:

        st.warning(
            "Existem erros de validação pendentes."
        )

    elif validation["warnings"] > 0:

        st.info(
            "Os dados apresentam avisos de validação."
        )

    else:

        st.success(
            "Nenhum problema de validação identificado."
        )


def render_quality_comparison(results):

    original = results["original_validation"]

    final = results["final_validation"]

    categories = [
        "Críticos",
        "Erros",
        "Avisos"
    ]

    before = [
        original["critical"],
        original["errors"],
        original["warnings"]
    ]

    after = [
        final["critical"],
        final["errors"],
        final["warnings"]
    ]

    figure = go.Figure()

    figure.add_trace(
        go.Bar(
            name="Antes",
            x=categories,
            y=before,
            text=before,
            marker_color=CHART_SECONDARY
        )
    )

    figure.add_trace(
        go.Bar(
            name="Depois",
            x=categories,
            y=after,
            text=after,
            marker_color=CHART_PRIMARY
        )
    )

    apply_chart_layout(
        figure,
        title="Comparativo de severidade",
        height=380
    )

    apply_bar_labels(figure)

    figure.update_layout(
        barmode="group",
        bargap=0.40,
        bargroupgap=0.10
    )

    figure.update_yaxes(
        range=[
            0,
            max(max(before), max(after), 1) * 1.25
        ],
        tickformat="d",
        dtick=max(
            1,
            max(max(before), max(after)) // 5
        )
    )

    figure.update_xaxes(
        showgrid=False
    )

    st.plotly_chart(
        figure,
        width="stretch",
        theme=None
    )


def render_quality_evolution(results):
    original = results[
        "original_validation"
    ]["total_issues"]

    final = results[
        "final_validation"
    ]["total_issues"]

    difference = original - final

    reduction = (
        difference / original * 100
        if original > 0
        else None
    )
    st.subheader("Evolução da qualidade")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Problemas iniciais",
        original
    )
    col2.metric(
        "Problemas finais",
        final,
        delta = final-original,
        delta_color="inverse"
    )
    col3.metric(
        "Redução de problemas",
        f"{reduction:.1f}%"
        if reduction is not None
        else "N/A"
    )



def build_issues_dataframe(validation):

    records = []

    for issue in validation.get("issues", []):

        category = issue.get(
            "category",
            "Não informada"
        )

        severity = str(
            issue.get("severity", "")
        ).upper()

        rows = issue.get("rows")

        if isinstance(rows, (list, tuple)):

            rows = ", ".join(
                str(row)
                for row in rows
            )

        elif rows is None:

            rows = "-"

        else:

            rows = str(rows)

        records.append({

            "Severidade": SEVERITY_LABELS.get(
                severity,
                severity
            ),

            "Categoria": CATEGORY_LABELS.get(
                category,
                category
            ),

            "Coluna": issue.get(
                "column",
                "Não informada"
            ),

            "Descrição": issue.get(
                "message",
                ""
            ),

            "Linhas afetadas": rows

        })

    return pd.DataFrame(
        records,
        columns=[
            "Severidade",
            "Categoria",
            "Coluna",
            "Descrição",
            "Linhas afetadas"
        ]
    )




def render_issues(results):

    st.subheader("Diagnóstico detalhado")

    validation_type = st.radio(
        "Etapa da validação",
        options=[
            "Validação inicial",
            "Validação final"
        ],
        index=1,
        horizontal=True
    )

    if validation_type == "Validação inicial":

        validation = results[
            "original_validation"
        ]

    else:

        validation = results[
            "final_validation"
        ]

    issues = build_issues_dataframe(
        validation
    )

    if issues.empty:

        st.success(
            "Nenhum problema identificado "
            "nesta etapa da validação."
        )

        return

    col1, col2, col3 = st.columns(3)

    with col1:

        severities = st.multiselect(
            "Severidade",
            options=sorted(
                issues["Severidade"]
                .dropna()
                .unique()
                .tolist()
            ),
            placeholder="Selecione uma opção"
        )

    with col2:

        categories = st.multiselect(
            "Categoria",
            options=sorted(
                issues["Categoria"]
                .dropna()
                .unique()
                .tolist()
            ),
            placeholder="Selecione uma opção"
        )

    with col3:

        columns = st.multiselect(
            "Coluna",
            options=sorted(
                issues["Coluna"]
                .dropna()
                .unique()
                .tolist()
            ),
            placeholder="Selecione uma opção"
        )

    filtered = issues.copy()

    if severities:

        filtered = filtered[
            filtered["Severidade"]
            .isin(severities)
        ]

    if categories:

        filtered = filtered[
            filtered["Categoria"]
            .isin(categories)
        ]

    if columns:

        filtered = filtered[
            filtered["Coluna"]
            .isin(columns)
        ]

    if filtered.empty:

        st.info(
            "Nenhum problema corresponde "
            "aos filtros selecionados."
        )

        return

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True
    )

    st.caption(
        f"Exibindo {len(filtered)} de "
        f"{len(issues)} problemas identificados."
    )




def render_quality():

    render_page_header(
        "Qualidade dos dados",
        "Diagnóstico e acompanhamento "
        "da integridade dos registros."
    )

    if not require_results():

        return

    results = get_results()

    render_quality_metrics(
        results["final_validation"]
    )

    st.divider()

    with st.container(border=True):

        render_quality_comparison(results)

    st.divider()

    render_quality_evolution(results)

    st.divider()

    render_issues(results)
