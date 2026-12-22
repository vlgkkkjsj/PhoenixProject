
APP_NAME = "PhoenixProject"
APP_VERSION = "1.0.0"
APP_SUBTITLE = "DATA INTELLIGENCE WORKSPACE"

# Identidade visual

BACKGROUND = "#080808"
SURFACE = "#141414"
SURFACE_HOVER = "#1C1C1C"

BORDER = "#292929"

TEXT_PRIMARY = "#F5F5F5"
TEXT_SECONDARY = "#A3A3A3"
TEXT_MUTED = "#737373"

ACCENT = "#D4D4D4"

# Gráficos

CHART_BACKGROUND = SURFACE
CHART_PRIMARY = "#D4D4D4"
CHART_SECONDARY = "#737373"
CHART_TERTIARY = "#404040"
CHART_TEXT = TEXT_PRIMARY
CHART_GRID = BORDER

CHART_PALETTE = [
    "#E5E5E5",
    "#A3A3A3",
    "#737373",
    "#525252",
    "#404040"
]

# Indicadores semânticos

SUCCESS = "#22C55E"
WARNING = "#EAB308"
ERROR = "#EF4444"
CRITICAL = "#DC2626"

# Navegação

PAGES = [
    "Visão geral",
    "Importação",
    "Dados",
    "Qualidade",
    "Estatísticas",
    "Auditoria",
    "Exportação"
]

# Exportação

EXCEL_MIME_TYPE = (
    "application/vnd.openxmlformats-"
    "officedocument.spreadsheetml.sheet"
)

# Traduções

SEVERITY_LABELS = {
    "CRITICAL": "Crítico",
    "ERROR": "Erro",
    "WARNING": "Aviso",
    "INFO": "Informação"
}

CATEGORY_LABELS = {
    "missing_value": "Valores ausentes",
    "missing_column": "Coluna obrigatória ausente",
    "invalid_numeric": "Valor numérico inválido",
    "invalid_date": "Data inválida",
    "duplicate": "Registro duplicado",
    "empty_dataframe": "Conjunto de dados vazio"
}

AUDIT_LABELS = {
    "rows": "Registros",
    "columns": "Colunas",
    "missing_values": "Valores ausentes",
    "duplicates": "Duplicatas",
    "validation": "Validação",
    "cleaning": "Limpeza",
    "metadata": "Metadados",

    "original_rows": "Registros originais",
    "final_rows": "Registros tratados",
    "removed_rows": "Registros removidos",

    "retention_percentage": "Taxa de retenção",
    "reduction_percentage": "Taxa de redução",

    "original_columns": "Colunas originais",
    "final_columns": "Colunas finais",
    "removed_columns": "Colunas removidas",
    "renamed_columns": "Colunas renomeadas",

    "original_missing_values": "Valores ausentes originais",
    "final_missing_values": "Valores ausentes finais",
    "missing_values_reduced": "Redução de valores ausentes",

    "original_exact_duplicates": "Duplicatas originais",
    "final_exact_duplicates": "Duplicatas finais",
    "duplicates_removed": "Duplicatas removidas",

    "original_issues": "Problemas originais",
    "final_issues": "Problemas finais",
    "issues_reduced": "Problemas reduzidos",

    "final_critical": "Problemas críticos",
    "final_errors": "Erros finais",
    "final_warnings": "Avisos finais",
    "final_warning": "Avisos finais",

    "empty_rows_removed": "Linhas vazias removidas",
    "empty_columns_removed": "Colunas vazias removidas",
    "text_field_cleaned": "Campos textuais tratados",
    "columns_renamed": "Colunas renomeadas"
}
