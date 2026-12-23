import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import json
from frontend.constants import AUDIT_LABELS
from frontend.session_manager import (
    has_results,
    get_results
)
from frontend.charts import (
    apply_chart_layout,
    apply_bar_labels,
    apply_horizontal_bar_layout
)

CHART_BACKGROUND = "#141414"
CHART_PRIMARY = "#D4D4D4"
CHART_SECONDARY = "#525252"
CHART_TEXT = "#F5F5F5"
CHART_GRID = "#262626"

def render_audit_metadata(audit):
    st.subheader("Identificação  do processamento")

    metadata = audit.get("metadata",{})

    col1,col2 = st.columns(2)

    with col1:
        st.caption("Identificador da auditoria")

        st.code(
            str(
                metadata.get(
                    "audit_id",
                    "Não informado"
                )
            ),
            language=None
        )
    with col2:
        st.caption("Data e horário de geração (UTC)")

        st.code(
            str(
                metadata.get(
                    "generated_at",
                    "Não informado"
                )
            ),
            language=None
        )
    st.caption(
        f"Arquivo processado:"
        f"{st.session_state.get('file_name', 'Não informado')}"
    )

def render_audit_metrics(results):

    audit= results["audit_report"]

    cleaning= results["cleaning_report"]

    rows = audit["rows"]

    missing=audit["missing_values"]

    renamed_columns = cleaning.get(
        "columns_renamed",
        {}
    )

    reduction = missing.get(
        "reduction_percentage"
    )

    col1,col2,col3,col4 = st.columns(4)

    col1.metric(
        "Registros removidos",
        rows["removed_rows"]
    )
    col2.metric(
        "Duplicatas removidas",
        cleaning["duplicates_removed"]
    )
    col3.metric(
        "Colunas renomeadas",
        len(renamed_columns)
    )
    col4.metric(
        "Redução de valores ausentes",
        f"{reduction:.1f}%"
        if reduction is not None
        else "N/A"
    )


def render_audit_comparison(audit):

    st.subheader(
        "Impacto do processamento"
    )

    indicators = [
        "Registros",
        "Colunas",
        "Valores ausentes",
        "Problemas de validação"
    ]

    before = [
        audit["rows"]["original_rows"],
        audit["columns"]["original_columns"],
        audit["missing_values"]["original_missing_values"],
        audit["validation"]["original_issues"]
    ]

    after = [
        audit["rows"]["final_rows"],
        audit["columns"]["final_columns"],
        audit["missing_values"]["final_missing_values"],
        audit["validation"]["final_issues"]
    ]

    figure = go.Figure()

    figure.add_trace(
        go.Bar(
            name="Antes",
            x=before,
            y=indicators,
            orientation="h",
            marker_color=CHART_SECONDARY,
            text=before
        )
    )

    figure.add_trace(
        go.Bar(
            name="Depois",
            x=after,
            y=indicators,
            orientation="h",
            marker_color=CHART_PRIMARY,
            text=after
        )
    )

    apply_chart_layout(
        figure,
        title="Comparativo de processamento",
        height=420,
        margin=dict(
            l=160,
            r=50,
            t=70,
            b=80
        )
    )

    apply_bar_labels(figure)

    apply_horizontal_bar_layout(
        figure,
        maximum=max(
            max(before),
            max(after),
            1
        )
    )

    figure.update_layout(
        barmode="group",
        bargap=0.30,
        bargroupgap=0.10
    )

    figure.update_xaxes(
        tickformat="d"
    )

    st.plotly_chart(
        figure,
        width="stretch",
        theme=None
    )


def render_cleaning_operations(cleaning):

    st.subheader("Operações de limpeza")

    st.caption(
        "Resumo das transformações realizadas "
        "durante o processamento."
    )

    operations = [
        {
            "Operação": "Remoção de duplicatas",
            "Quantidade": cleaning.get(
                "duplicates_removed", 0
            )
        },
        {
            "Operação": "Remoção de linhas vazias",
            "Quantidade": cleaning.get(
                "empty_rows_removed", 0
            )
        },
        {
            "Operação": "Remoção de colunas vazias",
            "Quantidade": cleaning.get(
                "empty_columns_removed", 0
            )
        },
        {
            "Operação": "Normalização de colunas",
            "Quantidade": len(
                cleaning.get(
                    "columns_renamed", {}
                )
            )
        },
        {
            "Operação": "Limpeza de campos textuais",
            "Quantidade": cleaning.get(
                "text_field_cleaned", 0
            )
        }
    ]
    operations_table = pd.DataFrame(
        operations
    )

    operations_table["Resultado"] = (
        operations_table["Quantidade"]
        .apply(
            lambda value:
            "Alterações realizadas"
            if value > 0
            else "Nenhuma alteração"
        )
    )

    st.dataframe(
        operations_table,
        width="stretch",
        hide_index=True
    )
def render_column_mapping(cleaning):

    st.subheader("Mapeamento de colunas")

    st.caption(
        "Correspondência entre os nomes originais "
        "e os nomes normalizados."
    )

    renamed_columns = cleaning.get(
        "columns_renamed",
        {}
    )

    if not renamed_columns:

        st.info(
            "Nenhuma coluna foi renomeada "
            "durante o processamento."
        )

        return

    mapping_table = pd.DataFrame(
        [
            {
                "Nome original": original,
                "Nome normalizado": normalized
            }
            for original, normalized
            in renamed_columns.items()
        ]
    )

    st.dataframe(
        mapping_table,
        width="stretch",
        hide_index=True
    )

def render_data_retention(audit):

    st.subheader("Retenção dos registros")

    rows = audit["rows"]

    original = rows["original_rows"]

    final = rows["final_rows"]

    removed = rows["removed_rows"]

    retention = rows.get(
        "retention_percentage"
    )
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Registros originais",
        original
    )
    col2.metric(
        "Registros preservados",
        final
    )
    col3.metric(
        "Registros removidos",
        removed
    )
    if original == 0 or retention is None:
        st.info(
            "Não existem registros suficientes "
            "para calcular a retenção."
        )
        return
    st.progress(
        min(
            1.0,
            max(
                0.0,
                retention / 100
            )
        ),
        text=(
            f"Taxa de retenção: "
            f"{retention:.2f}%"
        )
    )
    st.caption(
        f"{final} de {original} registros "
        "foram preservados após o processamento."
    )

def format_audit_value(value):

    if value is None:
        return "Não informado"

    if isinstance(value, (dict, list, tuple)):

        return json.dumps(
            value,
            ensure_ascii=False,
            default=str
        )

    if isinstance(value, float):

        return f"{value:.2f}"

    return str(value)


def render_audit_summary(results):

    st.subheader(
        "Relatório consolidado"
    )

    st.caption(
        "Indicadores técnicos registrados "
        "durante a auditoria."
    )

    audit_table = results["audit_table"]

    if audit_table.empty:

        st.info(
            "Nenhum indicador disponível."
        )

        return

    display_table = audit_table.copy()

    display_table = display_table.rename(
        columns={
            "category": "Categoria",
            "categoria": "Categoria",
            "indicator": "Indicador",
            "indicador": "Indicador",
            "value": "Valor",
            "valor": "Valor"
        }
    )

    for column in [
        "Categoria",
        "Indicador"
    ]:

        if column in display_table.columns:

            display_table[column] = (
                display_table[column]
                .apply(
                    lambda value: AUDIT_LABELS.get(
                        str(value),
                        str(value)
                    )
                )
            )

    if "Valor" in display_table.columns:

        display_table["Valor"] = (
            display_table["Valor"]
            .apply(format_audit_value)
            .astype("string")
        )

    st.dataframe(
        display_table,
        width="stretch",
        hide_index=True
    )

def render_type_conversion(results):

    st.subheader("Conversão de tipos")

    st.caption(
        "Rastreabilidade das conversões numéricas "
        "e de daras reakuzadas durante o processamento."
    )
    conversion = results.get(
        "conversion_report",[]
    )
    numeric_columns = conversion.get(
        "numeric_columns", []
    )
    date_columns = conversion.get(
        "date_columns", []
    )
    invalid_values = conversion.get(
        "invalid_values", []
    )
    total_invalid = conversion.get(
        "total_invalid_values",0
    )
    if not numeric_columns and not date_columns:
        st.info(
            "Nenhuma conversão de tipos foi realizada."
        )
    col1,col2,col3,col4 = st.columns(4)

    col1.metric(
        "Colunas convertidas",
        len(numeric_columns)+len(date_columns)
    )
    col2.metric(
        "Conversões numéricas",
        len(numeric_columns)
    )
    col3.metric(
        "Conversões de datas",
        len(date_columns)
    )
    col4.metric(
        "Valores inválidos",
        total_invalid
    )

    conversion_rows = []

    for conversion_type,columns in [
        ("Numérico", numeric_columns),
        ("Data", date_columns)
    ]:
        for column in columns:

            conversion_rows.append({
                "Coluna": column["column"],
                "Conversão": conversion_type,
                "Tipo original": column["original_type"],
                "Tipo final": column["converted_type"],
                "Valores válidos": column["valid_values"],
                "Valores inválidos": column["invalid_values"]
            })
    conversion_table = pd.DataFrame(
        conversion_rows
    )

    st.markdown("#### Resumo das conversões")

    st.dataframe(
        conversion_table,
        width="stretch",
        hide_index=True
    )
    st.markdown("#### Valores não convertidos")

    if not invalid_values:
        st.success(
            "Todos os valores não ausentes "
            "foram convertidos corretamente."
        )

        return

    st.warning(
        f"{total_invalid} valor(es) não puderam "
        "ser convertidos e foram substituídos "
        "por valores ausentes nos dados tratados."
    )        
    invalid_table = pd.DataFrame(
        invalid_values
    )

    invalid_table = invalid_table.rename(
        columns={
            "column": "Coluna",
            "row_index": "Índice do registro",
            "original_value": "Valor original",
            "expected_type": "Tipo esperado"
        }
    )

    invalid_table["Tipo esperado"] = (
        invalid_table["Tipo esperado"].replace({
            "numeric": "Numérico",
            "date": "Data"
        })
    )

    st.dataframe(
        invalid_table,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Os valores originais permanecem preservados "
        "no conjunto de dados original. "
        "Os índices correspondem ao DataFrame "
        "antes da conversão."
    )


def render_audit():

    st.title("Auditoria de dados")

    st.caption(
        "Rastreabilidade e transparência "
        "das operações de processamento."
    )

    st.divider()

    if not has_results():

        st.info(
            "Importe e processe um arquivo "
            "para visualizar sua auditoria."
        )

        return

    results = get_results()

    audit = results["audit_report"]

    cleaning = results["cleaning_report"]

    render_audit_metadata(audit)

    st.divider()

    render_audit_metrics(results)

    st.divider()

    render_audit_comparison(audit)

    st.divider()

    render_cleaning_operations(cleaning)

    st.divider()

    render_type_conversion(results)

    st.divider()

    render_column_mapping(cleaning)

    st.divider()

    render_data_retention(audit)

    st.divider()

    render_audit_summary(results)
